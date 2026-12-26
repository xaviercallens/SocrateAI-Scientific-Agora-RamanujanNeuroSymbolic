#!/usr/bin/env python3
"""Compile modules of this package with `lean`, against an already built TauCeti, inside bwrap.

Nothing is fetched. The sandbox has no network and no home directory; only OUT is writable.
TauCeti is third-party code and importing it runs its elaborators, hence the sandbox.

Usage:
    NIEMEIER_OUT=<dir> python3 build_local.py [--jobs N] Module.Name [Module.Name ...]
    NIEMEIER_OUT=<dir> python3 build_local.py --replay Module.Name [Module.Name ...]

`--replay` compiles nothing: it runs `leanchecker -v` on each named module, one module per
call, in the same sandbox, with the address space capped at 20 GB. `leanchecker` replays the
declarations of that module through the kernel; its imports are trusted, not replayed. It
takes a module name as a prefix; a module that has compiled sub-modules is replayed through a
tree of links that hides them (see `solo_root`).

Each named module is compiled, after every module it imports that has a source here and no
up-to-date .olean. Sources are looked up, in order, in `compat/`, in this directory, in
`../lean`, in `lean-m5/compat`, `lean-m5` and `lean` of the FrustratedOptimality checkout, then
in the TauCeti checkout. TauCeti modules that its own build directory already
holds are reused through symbolic links in OUT; the others are compiled into OUT. The TauCeti
directory is never written.

Environment:
    NIEMEIER_OUT   output directory for .olean files (required)
    TAUCETI_DIR    built TauCeti checkout (default: /mnt/data/xdev-cache/lean-m5/TauCeti)
    FRUSTRATED_DIR checkout of SocrateAI-Scientific-FrustratedOptimality, read only
                   (default: ~/xdev/SocrateAI-Scientific-FrustratedOptimality)
    ELAN_HOME      elan home holding the toolchain named in `lean-toolchain`
                   (default: ~/.elan, symlinks resolved)
"""
import concurrent.futures
import glob
import os
import re
import resource
import shutil
import subprocess
import sys
import threading
import time

HERE: str = os.path.dirname(os.path.abspath(__file__))
MAIN: str = os.path.normpath(os.path.join(HERE, "..", "lean"))
TAUCETI: str = os.environ.get("TAUCETI_DIR", "/mnt/data/xdev-cache/lean-m5/TauCeti")
ELAN: str = os.environ.get("ELAN_HOME") or os.path.realpath(os.path.expanduser("~/.elan"))
FRUSTRATED: str = os.environ.get(
    "FRUSTRATED_DIR",
    os.path.join(os.path.expanduser("~"), "xdev", "SocrateAI-Scientific-FrustratedOptimality"))
ROOTS: list[str] = [os.path.join(HERE, "compat"), HERE, MAIN,
                    os.path.join(FRUSTRATED, "lean-m5", "compat"),
                    os.path.join(FRUSTRATED, "lean-m5"),
                    os.path.join(FRUSTRATED, "lean"), TAUCETI]
IMPORT_RE: re.Pattern[str] = re.compile(
    r"^(?:(?:public|private|meta)\s+)*import\s+(?:all\s+)?(\S+)", re.M)
PRINT_LOCK: threading.Lock = threading.Lock()


def toolchain_bin() -> str:
    with open(os.path.join(HERE, "lean-toolchain")) as fh:
        name = fh.read().strip()
    return os.path.join(ELAN, "toolchains", name.replace("/", "--").replace(":", "---"), "bin")


def find_source(module: str) -> tuple[str, str] | None:
    """Return (source root, source file) of a module, or None for an external module."""
    rel = module.replace(".", "/") + ".lean"
    for root in ROOTS:
        path = os.path.join(root, rel)
        if os.path.exists(path):
            return root, path
    return None


def prebuilt(module: str) -> bool:
    """True if TauCeti's own build directory holds the module and it is a TauCeti source."""
    found = find_source(module)
    if found is None or found[0] != TAUCETI:
        return False
    return os.path.exists(os.path.join(TAUCETI, ".lake/build/lib/lean",
                                       module.replace(".", "/") + ".olean"))


def olean_path(module: str, out: str) -> str:
    """Where this script writes the compiled form of a module."""
    return os.path.join(out, module.replace(".", "/") + ".olean")


def plan(targets: list[str], out: str) -> dict[str, list[str]]:
    """Modules to compile, each with the modules of the plan it imports."""
    deps: dict[str, list[str]] = {}
    state: dict[str, bool] = {}

    def visit(module: str, forced: bool) -> bool:
        if module in state:
            return state[module]
        found = find_source(module)
        if found is None or prebuilt(module):
            state[module] = False
            return False
        state[module] = True  # provisional, also breaks cycles
        with open(found[1]) as fh:
            imports = IMPORT_RE.findall(fh.read())
        local = [imp for imp in imports if visit(imp, False)]
        olean = olean_path(module, out)
        fresh = os.path.exists(olean) and os.path.getmtime(olean) >= os.path.getmtime(found[1])
        # An import recompiled by an earlier run makes this module stale too.
        behind = fresh and any(
            os.path.exists(olean_path(imp, out))
            and os.path.getmtime(olean_path(imp, out)) > os.path.getmtime(olean)
            for imp in imports if find_source(imp) is not None and not prebuilt(imp))
        needed = forced or bool(local) or not fresh or behind
        state[module] = needed
        if needed:
            deps[module] = local
        return needed

    for target in targets:
        visit(target, True)
    return deps


def overlay(out: str) -> int:
    """Link TauCeti's own build outputs into OUT.

    Lean resolves every `TauCeti.*` module in the first search-path root that has a `TauCeti`
    directory, so the modules compiled here and the ones TauCeti already built must sit in one
    tree. The links point into the TauCeti checkout, which the sandbox mounts read-only.
    """
    src_root = os.path.join(TAUCETI, ".lake/build/lib/lean")
    made = 0
    for folder, _, files in os.walk(os.path.join(src_root, "TauCeti")):
        target = os.path.join(out, os.path.relpath(folder, src_root))
        os.makedirs(target, exist_ok=True)
        for name in files:
            if name.endswith((".hash", ".trace")):
                continue
            link = os.path.join(target, name)
            if not os.path.lexists(link):
                os.symlink(os.path.join(folder, name), link)
                made += 1
    return made


def sandbox(out: str, lean_path: str, cmd: list[str]) -> list[str]:
    bind_ro = ["/usr", "/bin", "/lib", "/lib64", "/etc", ELAN, TAUCETI, HERE,
               os.path.join(MAIN, "DualScale")]
    for extra in (os.path.join(FRUSTRATED, "lean", "FrustratedOptimality"),
                  os.path.join(FRUSTRATED, "lean-m5")):
        if os.path.isdir(extra):
            bind_ro.append(extra)
    args = ["nice", "-n", "19", "bwrap", "--die-with-parent", "--unshare-net", "--clearenv",
            "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp"]
    for path in bind_ro:
        args += ["--ro-bind", path, path]
    args += ["--bind", out, out, "--setenv", "PATH", toolchain_bin() + ":/usr/bin:/bin",
             "--setenv", "HOME", "/tmp", "--setenv", "LEAN_PATH", lean_path, "--chdir", out]
    return args + cmd


def compile_one(module: str, out: str, lean_path: str, threads: int) -> int:
    found = find_source(module)
    assert found is not None
    root, src = found
    rel = module.replace(".", "/")
    os.makedirs(os.path.dirname(os.path.join(out, rel)), exist_ok=True)
    lean = os.path.join(toolchain_bin(), "lean")
    start = time.time()
    res = subprocess.run(
        sandbox(out, lean_path, [lean, f"-j{threads}", "-R", root, "-o",
                                 os.path.join(out, rel + ".olean"),
                                 "-i", os.path.join(out, rel + ".ilean"), src]),
        capture_output=True, text=True)
    with PRINT_LOCK:
        print(f"=== {module} [{os.path.relpath(src, HERE)}]: rc={res.returncode} "
              f"{time.time() - start:.0f}s", flush=True)
        text = (res.stdout + res.stderr).strip()
        if text:
            print(text, flush=True)
    return res.returncode


def cap_memory() -> None:
    limit = 20_000_000 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))


def solo_root(module: str, out: str) -> str | None:
    """Search-path root that hides the compiled sub-modules of `module`.

    `leanchecker` takes its argument as a prefix: given `A.B` it also replays `A.B.C`. With two
    modules in one call, the `leanchecker` of Lean v4.36.0 dies with a segmentation fault while
    it imports the second one. For a module that has compiled sub-modules, build under
    OUT/.solo a tree of links to OUT without them and return it; return None when there is
    nothing to hide. The files of the module itself are copied, not linked: `leanchecker`
    does not see a linked .olean as a module to replay. They are copied again at every call.
    """
    rel = module.replace(".", os.sep)
    below = os.path.join(out, rel)
    if not any(name.endswith(".olean") for _, _, names in os.walk(below) for name in names):
        return None
    root = os.path.join(out, ".solo", module)
    own_dir, own_stem = os.path.dirname(rel), os.path.basename(rel) + "."
    for folder, dirs, files in os.walk(os.path.join(out, module.split(".")[0])):
        here = os.path.relpath(folder, out)
        if here == rel:
            dirs[:] = []
            continue
        os.makedirs(os.path.join(root, here), exist_ok=True)
        for name in files:
            link = os.path.join(root, here, name)
            if here == own_dir and name.startswith(own_stem):
                shutil.copy2(os.path.join(folder, name), link + ".tmp")
                os.replace(link + ".tmp", link)
            elif not os.path.lexists(link):
                os.symlink(os.path.join(folder, name), link)
    return root


def replay(modules: list[str], out: str, lean_path: str) -> int:
    worst = 0
    for module in modules:
        start = time.time()
        root = solo_root(module, out)
        path = lean_path if root is None else ":".join([root] + lean_path.split(":")[1:])
        res = subprocess.run(sandbox(out, path, ["leanchecker", "-v", module]),
                             capture_output=True, text=True, preexec_fn=cap_memory)
        lines = (res.stdout + res.stderr).strip().splitlines()
        note = "" if root is None else " [sub-modules hidden]"
        print(f"=== replay {module}: rc={res.returncode} {time.time() - start:.0f}s "
              f"({len(lines)} line(s) of output){note}", flush=True)
        for line in lines[-3:]:
            print(line[:300], flush=True)
        worst = max(worst, abs(res.returncode))
    return 1 if worst else 0


def main(argv: list[str]) -> int:
    jobs = 1
    if argv[:1] == ["--jobs"]:
        jobs = int(argv[1])
        argv = argv[2:]
    do_replay = argv[:1] == ["--replay"]
    if do_replay:
        argv = argv[1:]
    out = os.environ.get("NIEMEIER_OUT")
    if not out or not os.path.isdir(out):
        raise SystemExit("set NIEMEIER_OUT to an existing directory")
    out = os.path.abspath(out)
    pkgs = sorted(glob.glob(os.path.join(TAUCETI, ".lake/packages/*/.lake/build/lib/lean")))
    lean_path = ":".join([out] + pkgs)
    print(f"overlay: {overlay(out)} new link(s) to TauCeti's build", flush=True)
    if do_replay:
        return replay(argv, out, lean_path)
    deps = plan(argv, out)
    print(f"plan: {len(deps)} module(s), {jobs} job(s)", flush=True)
    done: set[str] = set()
    failed = False
    running: dict[concurrent.futures.Future[int], str] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        while (len(done) < len(deps) and not failed) or running:
            if not failed:
                for module, needs in deps.items():
                    if (module not in done and module not in running.values()
                            and all(n in done for n in needs) and len(running) < jobs):
                        running[pool.submit(compile_one, module, out, lean_path,
                                            2 if jobs > 1 else 4)] = module
            if not running:
                break
            finished, _ = concurrent.futures.wait(
                running, return_when=concurrent.futures.FIRST_COMPLETED)
            for fut in finished:
                module = running.pop(fut)
                if fut.result() != 0:
                    failed = True
                else:
                    done.add(module)
    print(f"built {len(done)}/{len(deps)}" + (" FAILED" if failed else ""), flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

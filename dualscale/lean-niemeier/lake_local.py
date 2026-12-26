#!/usr/bin/env python3
"""Run `lake <args>` for this package with no network, on checkouts that already exist.

`lake build` on a fresh clone downloads TauCeti, Mathlib and the package `lean-m5` of
SocrateAI-Scientific-FrustratedOptimality into `.lake/packages`, then compiles them. This
script gives Lake the same layout without any download: inside a bwrap sandbox that has no
network (`--unshare-net`) it mounts

* this package at its own path, through an overlay: Lake's writes (`.lake/`, and
  `lake-manifest.json` after `lake update`) land in a work directory, not in the repository;
* the packages of an already built TauCeti checkout (Mathlib and its dependencies) at
  `.lake/packages`, through an overlay;
* that TauCeti checkout at `.lake/packages/TauCeti`, through an overlay, so the checkout
  itself is never written to;
* a checkout of SocrateAI-Scientific-FrustratedOptimality at the pinned commit at
  `.lake/packages/leech_m5`.

Lake does not fetch a git dependency whose checkout is already at the required commit, so
`lake update` and `lake build` both run offline. `lakefile.toml` is used as it is.

Not covered: the route that fetches everything from GitHub. It has not been run.

Environment:
  NIEMEIER_LAKE   work directory (default /mnt/data/xdev-cache/lean-niemeier/lake)
  TAUCETI_DIR     built TauCeti checkout (default /mnt/data/xdev-cache/lean-m5/TauCeti)
  LEECH_M5_DIR    checkout of FrustratedOptimality at the pinned commit
                  (default $NIEMEIER_LAKE/leech_m5)
  ELAN_HOME       elan directory (default ~/.elan, symlinks resolved)
  NIEMEIER_CPUS   CPU list for taskset (default 0-3)

Usage:
  python3 lake_local.py update --keep-toolchain
  python3 lake_local.py build
"""
from __future__ import annotations

import os
import subprocess
import sys

HERE: str = os.path.dirname(os.path.abspath(__file__))
DUALSCALE: str = os.path.normpath(os.path.join(HERE, ".."))
WORK: str = os.environ.get("NIEMEIER_LAKE", "/mnt/data/xdev-cache/lean-niemeier/lake")
TAUCETI: str = os.environ.get("TAUCETI_DIR", "/mnt/data/xdev-cache/lean-m5/TauCeti")
LEECH_M5: str = os.environ.get("LEECH_M5_DIR", os.path.join(WORK, "leech_m5"))
ELAN: str = os.environ.get("ELAN_HOME") or os.path.realpath(os.path.expanduser("~/.elan"))
CPUS: str = os.environ.get("NIEMEIER_CPUS", "0-3")


def toolchain_bin() -> str:
    """Directory of the binaries of the toolchain named in `lean-toolchain`."""
    with open(os.path.join(HERE, "lean-toolchain"), encoding="utf-8") as handle:
        name = handle.read().strip()
    return os.path.join(ELAN, "toolchains", name.replace("/", "--").replace(":", "---"), "bin")


def layer(name: str) -> tuple[str, str]:
    """Create and return the (upper, work) directories of the overlay called `name`."""
    upper = os.path.join(WORK, "up", name)
    work = os.path.join(WORK, "work", name)
    os.makedirs(upper, exist_ok=True)
    os.makedirs(work, exist_ok=True)
    return upper, work


def command(lake_args: list[str]) -> list[str]:
    """The sandboxed `lake` command line."""
    packages = os.path.join(HERE, ".lake", "packages")
    pkg_up, pkg_work = layer("pkg")
    deps_up, deps_work = layer("packages")
    tau_up, tau_work = layer("TauCeti")
    os.makedirs(os.path.join(pkg_up, ".lake", "packages"), exist_ok=True)
    os.makedirs(os.path.join(deps_up, "TauCeti"), exist_ok=True)
    os.makedirs(os.path.join(deps_up, "leech_m5"), exist_ok=True)
    tool = toolchain_bin()
    args = ["nice", "-n", "19", "ionice", "-c3", "taskset", "-c", CPUS,
            "bwrap", "--die-with-parent", "--unshare-net", "--clearenv"]
    for path in ("/usr", "/bin", "/lib", "/lib64", "/etc"):
        args += ["--ro-bind", path, path]
    args += ["--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
             "--ro-bind", ELAN, ELAN, "--ro-bind", DUALSCALE, DUALSCALE,
             "--overlay-src", HERE, "--overlay", pkg_up, pkg_work, HERE,
             "--overlay-src", os.path.join(TAUCETI, ".lake", "packages"),
             "--overlay", deps_up, deps_work, packages,
             "--overlay-src", TAUCETI,
             "--overlay", tau_up, tau_work, os.path.join(packages, "TauCeti"),
             "--bind", LEECH_M5, os.path.join(packages, "leech_m5"),
             "--setenv", "PATH", tool + ":/usr/bin:/bin", "--setenv", "HOME", "/tmp",
             "--setenv", "ELAN_HOME", ELAN, "--setenv", "MATHLIB_NO_CACHE_ON_UPDATE", "1",
             "--chdir", HERE, os.path.join(tool, "lake")]
    return args + lake_args


def main(argv: list[str]) -> int:
    """Check that the checkouts exist, then run Lake in the sandbox."""
    for path in (TAUCETI, os.path.join(TAUCETI, ".lake", "packages", "mathlib"), LEECH_M5,
                 os.path.join(toolchain_bin(), "lake")):
        if not os.path.exists(path):
            print(f"missing: {path}", file=sys.stderr)
            return 2
    return subprocess.run(command(argv), check=False).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

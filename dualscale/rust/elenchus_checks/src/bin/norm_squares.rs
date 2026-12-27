//! Second computation, in Rust, of H107, H108 and H109 of round 9 (`docs/elenchus/autoresearch`):
//! g(n) = least number of elements of T = { N(a, b)^2 : N(a, b) > 0 } with sum n, for three norm forms
//!   Z[i]              N = a^2 + b^2            (H107)
//!   Z[sqrt(-2)]       N = a^2 + 2 b^2          (H108, false in its second clause)
//!   integers of Q(sqrt(-7))   N = a^2 + a b + 2 b^2   (H109)
//! Written 2026-12-27 by an AI agent; no human review.
//!
//! EXACT: integers only. Route: the plain recurrence g(n) = 1 + min over t in T, t <= n, of g(n - t), on the
//! whole range. The Python experiments use level sets with shifted boolean arrays on the whole range and this
//! recurrence only up to 20000, so the two computations agree on the method for n <= 20000 and differ above.
//! The expected values below were copied from `results/H107.json`, `H108.json`, `H109.json` before the first
//! run of this program. One JSON line per form; a control is a perturbed statement that must come out false.
//! Exit code 0 only if every expected value is found and every control fails.
//!
//! Usage: norm_squares [N]   (default 10000000; the expected values are those of N = 10000000)

use std::time::Instant;

#[derive(Clone, Copy)]
struct Form {
    id: &'static str,
    ring: &'static str,
    cross: u64, // coefficient of a b
    last: u64,  // coefficient of b^2
}

/// Values of a^2 + cross a b + last b^2 up to `root`, over all integers a, b (0 excluded).
/// For b >= 0 and a of either sign the form takes a^2 + cross a b + last b^2 and a^2 - cross a b + last b^2;
/// (a, b) and (-a, -b) give the same value, so b >= 0 is enough.
fn norms(f: Form, root: u64) -> Vec<bool> {
    let mut is = vec![false; (root + 1) as usize];
    let r = root as i64;
    let (c, l) = (f.cross as i64, f.last as i64);
    let mut b = 0i64;
    while l * b * b - (c * c * b * b) / 4 - 1 <= r {
        let mut a = -(2 * (r as f64).sqrt() as i64) - c * b - 2;
        let stop = -a;
        while a <= stop {
            let v = a * a + c * a * b + l * b * b;
            if v > 0 && v <= r { is[v as usize] = true; }
            a += 1;
        }
        b += 1;
    }
    is
}

fn elements(f: Form, n_max: u64) -> Vec<u64> {
    let mut root = (n_max as f64).sqrt() as u64;
    while (root + 1) * (root + 1) <= n_max { root += 1; }
    while root * root > n_max { root -= 1; }
    let is = norms(f, root);
    (1..=root).filter(|&x| is[x as usize]).map(|x| x * x).collect()
}

/// g(0) = 0, g(n) = 1 + min g(n - t). 255 would mean "not representable" (cannot happen: 1 is in T).
fn min_terms(t: &[u64], n_max: usize) -> Vec<u8> {
    let mut g = vec![0u8; n_max + 1];
    for n in 1..=n_max {
        let mut best = u8::MAX;
        for &s in t {
            let s = s as usize;
            if s > n { break; }
            let v = g[n - s];
            if v < best {
                best = v;
                if v == 0 { break; }
            }
        }
        g[n] = best + 1;
    }
    g
}

fn list(v: &[u64]) -> String {
    format!("[{}]", v.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(", "))
}

fn needing(g: &[u8], k: u8) -> Vec<u64> {
    (1..g.len()).filter(|&n| g[n] == k).map(|n| n as u64).collect()
}

struct Line {
    ok: bool,
    controls_failed: u32,
    controls_total: u32,
    json: String,
}

fn run(f: Form, n_max: usize, full: bool) -> Line {
    let t0 = Instant::now();
    let t = elements(f, n_max as u64);
    let g = min_terms(&t, n_max);
    let top = *g[1..].iter().max().unwrap();
    let hist: Vec<u64> = (1..=top).map(|k| g[1..].iter().filter(|&&v| v == k).count() as u64).collect();
    let need_top = needing(&g, top);
    let need_second = needing(&g, top - 1);
    let mut ok = true;
    let mut controls: Vec<(String, bool)> = Vec::new();
    let extra: String;
    // control common to the three forms: the recurrence without the second element of T gives another table
    let mut t_drop = t.clone();
    let dropped = t_drop.remove(1);
    let g_drop = min_terms(&t_drop, n_max.min(200_000));
    let top_drop = *g_drop[1..].iter().max().unwrap();
    controls.push((format!("without the element {dropped} the maximum is still {top} (n <= 200000): it is {top_drop}"), top_drop == top));
    match f.id {
        "H107" => {
            let six = [15u64, 39, 60, 63, 78, 159, 240];
            if full {
                ok &= top == 6 && need_top == six && need_second.len() == 693 && need_second.last() == Some(&9961472);
            } else {
                ok &= top == 6 && need_top == six;
            }
            ok &= t[..6] == [1, 4, 16, 25, 64, 81];
            controls.push(("five always suffice".into(), top <= 5));
            extra = format!("\"need six\":{},\"need five: how many, largest\":[{}, {}]",
                            list(&need_top), need_second.len(), need_second.last().copied().unwrap_or(0));
        }
        "H108" => {
            let chain: Vec<u64> = (0..).map(|a| 71u64 << (2 * a)).take_while(|&v| v as usize <= n_max).collect();
            let gs: Vec<u64> = chain.iter().map(|&v| g[v as usize] as u64).collect();
            let odd: Vec<u64> = need_top.iter().copied().filter(|n| n % 4 != 0).collect();
            // the decomposition that refutes the descent: 284 = 11^2 + 9^2 + 9^2 + 1^2 with 11 = 9 + 2, 9 = 9 + 0, 1 = 1 + 0
            let witness = t.contains(&121) && t.contains(&81) && t.contains(&1) && 121 + 81 + 81 + 1 == 284;
            ok &= top == 5 && witness && gs[0] == 5 && gs.get(1) == Some(&4);
            if full {
                ok &= need_top.len() == 49 && odd.len() == 27 && odd.last() == Some(&1559)
                    && gs == [5, 4, 4, 4, 4, 4, 4, 4, 4];
            }
            ok &= t[..8] == [1, 4, 9, 16, 36, 64, 81, 121];
            controls.push(("four always suffice".into(), top <= 4));
            controls.push(("71 * 4^a needs five for every a (the second clause of H108)".into(), gs.iter().all(|&v| v == 5)));
            extra = format!("\"g(71 * 4^a)\":{},\"need five: how many, how many not divisible by 4, the largest of those\":[{}, {}, {}],\"284 = 121 + 81 + 81 + 1 with the four terms in the set\":{}",
                            list(&gs), need_top.len(), odd.len(), odd.last().copied().unwrap_or(0), witness);
        }
        _ => {
            let need_six = needing(&g, 6);
            ok &= top == 8 && need_top == [47] && need_second == [31, 43, 46, 79] && need_six.len() == 23;
            ok &= t[..6] == [1, 4, 16, 49, 64, 81];
            controls.push(("seven always suffice".into(), top <= 7));
            extra = format!("\"need eight\":{},\"need seven\":{},\"need six: how many, largest\":[{}, {}]",
                            list(&need_top), list(&need_second), need_six.len(), need_six.last().copied().unwrap_or(0));
        }
    }
    let failed = controls.iter().filter(|c| !c.1).count() as u32;
    let total = controls.len() as u32;
    let ctl = controls.iter().map(|(n, v)| format!("\"{}: {}\"", n, if *v { "TRUE (control missed)" } else { "false" }))
        .collect::<Vec<_>>().join(",");
    let json = format!(
        "{{\"check\":\"{} squares of norms of {}\",\"kind\":\"EXACT\",\"ok\":{},\"range\":\"1 <= n <= {}\",\"elements of the set\":{},\"first elements\":{},\"maximum of g\":{},\"how many n with g = 1, 2, ...\":{},{},\"controls_failed\":{},\"controls_total\":{},\"controls\":[{}],\"seconds\":{:.1}}}",
        f.id, f.ring, ok, n_max, t.len(), list(&t[..8.min(t.len())]), top, list(&hist), extra, failed, total, ctl,
        t0.elapsed().as_secs_f64());
    Line { ok, controls_failed: failed, controls_total: total, json }
}

fn main() {
    let n_max: usize = std::env::args().nth(1).map(|s| s.parse().expect("N must be an integer")).unwrap_or(10_000_000);
    let full = n_max == 10_000_000;
    let forms = [
        Form { id: "H107", ring: "Z[i], a^2 + b^2", cross: 0, last: 1 },
        Form { id: "H108", ring: "Z[sqrt(-2)], a^2 + 2 b^2", cross: 0, last: 2 },
        Form { id: "H109", ring: "the integers of Q(sqrt(-7)), a^2 + a b + 2 b^2", cross: 1, last: 2 },
    ];
    let lines: Vec<Line> = std::thread::scope(|sc| {
        let hs: Vec<_> = forms.iter().map(|&f| sc.spawn(move || run(f, n_max, full))).collect();
        hs.into_iter().map(|h| h.join().expect("a thread failed")).collect()
    });
    let mut bad = false;
    for l in &lines {
        println!("{}", l.json);
        bad |= !l.ok || l.controls_failed != l.controls_total;
    }
    if !full {
        eprintln!("N is not 10000000: only the values that do not depend on the range were compared");
    }
    std::process::exit(if bad { 1 } else { 0 });
}

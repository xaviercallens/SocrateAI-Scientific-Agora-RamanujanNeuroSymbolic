//! Independent re-computation, in Rust, of statements kept by the autoresearch loop
//! (`docs/elenchus/autoresearch`). Written 2026-12-27 by an AI agent; no human review.
//!
//! Two kinds of check, never mixed:
//!   * EXACT  : integer arithmetic only (u64 bit sets, i64, i128); a finite check, reproducible.
//!   * FLOAT  : double precision, no error bound; it can contradict a statement, it cannot certify one.
//!   * MULTIPRECISION : a truncating floating point written here (no interval, no error bound), for the one
//!     check that needs up to 20224 bits. Same standing as FLOAT.
//! The certified results are the ones of the Python interval scripts and of Lean; this program shares
//! no code with them. Each check prints one JSON line; a control is a perturbed statement that must
//! come out false. Exit code 0 only if every check holds and every control fails.
//!
//! Usage: elenchus_checks [N_loesch] [N_six] [path of results/H88.json]   (defaults 1000000000, 1000000, the file of this repository)

use std::f64::consts::PI;
use std::time::Instant;

// ---------------------------------------------------------------------------------------------
// small complex arithmetic
// ---------------------------------------------------------------------------------------------
#[derive(Clone, Copy, Debug)]
struct C {
    re: f64,
    im: f64,
}
impl C {
    fn new(re: f64, im: f64) -> C { C { re, im } }
    fn add(self, o: C) -> C { C::new(self.re + o.re, self.im + o.im) }
    fn sub(self, o: C) -> C { C::new(self.re - o.re, self.im - o.im) }
    fn mul(self, o: C) -> C { C::new(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re) }
    fn scale(self, k: f64) -> C { C::new(self.re * k, self.im * k) }
    fn div(self, o: C) -> C {
        let d = o.re * o.re + o.im * o.im;
        C::new((self.re * o.re + self.im * o.im) / d, (self.im * o.re - self.re * o.im) / d)
    }
    fn abs(self) -> f64 { self.re.hypot(self.im) }
    fn exp(self) -> C { let e = self.re.exp(); C::new(e * self.im.cos(), e * self.im.sin()) }
    /// x^(-s) for real x > 0
    fn rpow_neg(x: f64, s: C) -> C { s.scale(-x.ln()).exp() }
}

/// Hurwitz zeta by Euler-Maclaurin (N = 40 terms, 10 Bernoulli corrections).
fn hurwitz(s: C, a: f64) -> C {
    const B: [f64; 10] = [
        1.0 / 6.0, -1.0 / 30.0, 1.0 / 42.0, -1.0 / 30.0, 5.0 / 66.0, -691.0 / 2730.0, 7.0 / 6.0,
        -3617.0 / 510.0, 43867.0 / 798.0, -174611.0 / 330.0,
    ];
    let n = 40usize;
    let mut sum = C::new(0.0, 0.0);
    for k in 0..n {
        sum = sum.add(C::rpow_neg(k as f64 + a, s));
    }
    let x = n as f64 + a;
    let xs = C::rpow_neg(x, s); // x^(-s)
    let one = C::new(1.0, 0.0);
    sum = sum.add(xs.scale(x).div(s.sub(one))).add(xs.scale(0.5));
    // sum_k B_2k/(2k)! * s(s+1)...(s+2k-2) * x^(-s-2k+1)
    let mut poch = s; // s (s+1) ... (s+2k-2)
    let mut fact = 2.0; // (2k)!
    let mut xpow = xs.scale(1.0 / x); // x^(-s-1)
    for (k, b) in B.iter().enumerate() {
        let kk = k + 1;
        sum = sum.add(poch.mul(xpow).scale(b / fact));
        // next: multiply poch by (s+2kk-1)(s+2kk), fact by (2kk+1)(2kk+2), xpow by x^-2
        poch = poch.mul(s.add(C::new(2.0 * kk as f64 - 1.0, 0.0))).mul(s.add(C::new(2.0 * kk as f64, 0.0)));
        fact *= (2.0 * kk as f64 + 1.0) * (2.0 * kk as f64 + 2.0);
        xpow = xpow.scale(1.0 / (x * x));
    }
    sum
}
fn zeta(s: C) -> C { hurwitz(s, 1.0) }
fn l_chi4(s: C) -> C { C::rpow_neg(4.0, s).mul(hurwitz(s, 0.25).sub(hurwitz(s, 0.75))) }

// ---------------------------------------------------------------------------------------------
// EXACT 1: least number of squares of Loeschian numbers (H76, and the hypothesis of the reduction)
// ---------------------------------------------------------------------------------------------
fn loeschian_squares(limit: u64) -> Vec<u64> {
    // Loeschian numbers m^2 + m n + n^2 <= sqrt(limit), then their squares (0 excluded)
    let root = (limit as f64).sqrt() as u64 + 2;
    let mut is = vec![false; (root + 1) as usize];
    let mut m = 0u64;
    while m * m <= root {
        let mut n = 0u64;
        while m * m + m * n + n * n <= root {
            is[(m * m + m * n + n * n) as usize] = true;
            n += 1;
        }
        m += 1;
    }
    (1..=root).filter(|&x| is[x as usize] && x * x <= limit).map(|x| x * x).collect()
}

fn next_layer(src: &[u64], squares: &[u64], threads: usize) -> Vec<u64> {
    let words = src.len();
    let mut dst = src.to_vec();
    let block = 4096usize;
    let per = ((words / threads / block) + 1) * block;
    std::thread::scope(|sc| {
        for (ti, chunk) in dst.chunks_mut(per).enumerate() {
            let base = ti * per;
            sc.spawn(move || {
                for (bi, blk) in chunk.chunks_mut(block).enumerate() {
                    let w0 = base + bi * block;
                    if blk.iter().all(|&w| w == u64::MAX) { continue; }
                    let top_bit = ((w0 + blk.len()) as u64) * 64;
                    for (si, &s) in squares.iter().enumerate() {
                        if s >= top_bit { break; }
                        let off = (s / 64) as usize;
                        let b = (s % 64) as u32;
                        let start = if off > w0 { off - w0 } else { 0 };
                        for i in start..blk.len() {
                            let j = w0 + i - off;
                            let mut v = src[j] << b;
                            if b > 0 && j > 0 { v |= src[j - 1] >> (64 - b); }
                            blk[i] |= v;
                        }
                        if si % 32 == 31 && blk.iter().all(|&w| w == u64::MAX) { break; }
                    }
                }
            });
        }
    });
    dst
}

fn get(bits: &[u64], n: u64) -> bool { bits[(n / 64) as usize] >> (n % 64) & 1 == 1 }

/// n = 16^j m with m = 8 (mod 16), or m in extra
fn in_family(mut n: u64, extra: &[u64]) -> bool {
    loop {
        if n % 16 == 8 || extra.contains(&n) { return true; }
        if n % 16 != 0 || n == 0 { return false; }
        n /= 16;
    }
}

fn check_loesch(nmax: u64, threads: usize) -> bool {
    let t0 = Instant::now();
    let squares = loeschian_squares(nmax);
    let words = (nmax / 64 + 1) as usize;
    let mut layer = vec![0u64; words];
    layer[0] = 1; // 0 is the empty sum
    let (mut l7, mut l8) = (Vec::new(), Vec::new());
    for k in 1..=9 {
        layer = next_layer(&layer, &squares, threads); // sums of at most k squares
        if k == 7 { l7 = layer.clone(); }
        if k == 8 { l8 = layer.clone(); }
    }
    let l9 = &layer;
    let l8 = &l8;
    let mut not8: Vec<u64> = Vec::new();
    let mut not9 = 0u64;
    let mut bad_family = 0u64; // n where (n not in L7) != in_family(n, [121, 137])
    let mut first_bad: Option<u64> = None;
    let mut bad_no121 = 0u64; // control: family without 121
    let mut seven_viol: Vec<u64> = Vec::new(); // n > 137, n mod 16 not in {0, 8}, not a sum of 7
    let mut seven_viol_120 = 0u64; // control: threshold 120 instead of 137
    let mut need8 = 0u64;
    for n in 1..=nmax {
        let s7 = get(&l7, n);
        if !get(l8, n) { if not8.len() < 10 { not8.push(n); } }
        if !get(l9, n) { not9 += 1; }
        if !s7 { need8 += 1; }
        if (!s7) != in_family(n, &[121, 137]) { bad_family += 1; if first_bad.is_none() { first_bad = Some(n); } }
        if (!s7) != in_family(n, &[137]) { bad_no121 += 1; }
        let r = n % 16;
        if r != 0 && r != 8 && !s7 {
            if n > 137 && seven_viol.len() < 10 { seven_viol.push(n); }
            if n > 120 { seven_viol_120 += 1; }
        }
    }
    let ok = not8 == vec![137] && not9 == 0 && bad_family == 0 && seven_viol.is_empty();
    let controls_fail = (bad_no121 > 0) as u32 + (seven_viol_120 > 0) as u32 + (!get(l8, 137)) as u32;
    println!(
        "{{\"check\":\"H76 and the hypothesis of the reduction, exact\",\"kind\":\"EXACT\",\"ok\":{},\"range\":\"1 <= n <= {}\",\"loeschian_squares\":{},\"not_sum_of_8\":{:?},\"not_sum_of_9\":{},\"need_at_least_8\":{},\"family_mismatches\":{},\"first_mismatch\":{},\"seven_squares_fail_above_137_outside_0_8_mod_16\":{:?},\"controls_failed\":{},\"controls_total\":3,\"controls\":\"family without 121: {} mismatches; threshold 120: {} violations; 137 as a sum of 8: {}\",\"threads\":{},\"seconds\":{:.1}}}",
        ok, nmax, squares.len(), not8, not9, need8, bad_family, opt(first_bad), seven_viol, controls_fail,
        bad_no121, seven_viol_120, get(l8, 137), threads, t0.elapsed().as_secs_f64()
    );
    ok && controls_fail == 3
}

// ---------------------------------------------------------------------------------------------
// EXACT 2: coefficients of the alternating theta series of Z^6 against the divisor formula (H83 b)
// ---------------------------------------------------------------------------------------------
/// An optional number as JSON: the number, or null.
fn opt<T: std::fmt::Display>(o: Option<T>) -> String {
    match o {
        Some(v) => v.to_string(),
        None => "null".to_string(),
    }
}

fn check_six(nmax: usize) -> bool {
    let t0 = Instant::now();
    // theta(q) = sum_m (-1)^m q^(m^2): sparse (exponent, coefficient)
    let mut sparse: Vec<(usize, i64)> = vec![(0, 1)];
    let mut m = 1usize;
    while m * m <= nmax {
        sparse.push((m * m, if m % 2 == 0 { 2 } else { -2 }));
        m += 1;
    }
    let mut a = vec![0i64; nmax + 1];
    a[0] = 1;
    for _ in 0..6 {
        let mut b = vec![0i64; nmax + 1];
        for &(e, c) in &sparse {
            for n in e..=nmax {
                b[n] += c * a[n - e];
            }
        }
        a = b;
    }
    // divisor sums
    let chi = |n: usize| -> i64 { match n % 4 { 1 => 1, 3 => -1, _ => 0 } };
    let mut left = vec![0i64; nmax + 1]; // sum chi(n/d) d^2
    let mut right = vec![0i64; nmax + 1]; // sum chi(d) d^2
    for d in 1..=nmax {
        let d2 = (d as i64) * (d as i64);
        let cd = chi(d);
        let mut k = 1usize;
        while d * k <= nmax {
            left[d * k] += chi(k) * d2;
            right[d * k] += cd * d2;
            k += 1;
        }
    }
    let formula = |n: usize, c: i64| -> i64 {
        -16 * left[n] + 4 * right[n] + if n % 2 == 0 { c * left[n / 2] - 8 * right[n / 2] } else { 0 }
    };
    let mut mism = 0u64;
    let mut mism_control = 0u64;
    let mut first_control: Option<usize> = None;
    for n in 1..=nmax {
        if a[n] != formula(n, 128) { mism += 1; }
        if a[n] != formula(n, 127) { mism_control += 1; if first_control.is_none() { first_control = Some(n); } }
    }
    let ok = mism == 0 && a[0] == 1;
    println!(
        "{{\"check\":\"H83 (b): alternating theta series of Z^6 against the divisor formula, exact\",\"kind\":\"EXACT\",\"ok\":{},\"range\":\"1 <= n <= {}\",\"mismatches\":{},\"a(1..6)\":{:?},\"controls_failed\":{},\"controls_total\":1,\"controls\":\"127 in place of 128: {} mismatches, first at n = {}\",\"seconds\":{:.1}}}",
        ok, nmax, mism, &a[1..7], (mism_control > 0) as u32, mism_control, opt(first_control), t0.elapsed().as_secs_f64()
    );
    ok && mism_control > 0
}

// ---------------------------------------------------------------------------------------------
// FLOAT 1: honeycomb and kagome inequalities (H84, H85)
// ---------------------------------------------------------------------------------------------
fn tri_counts(kmax: usize) -> Vec<f64> {
    let mut r = vec![0f64; kmax + 1];
    let b = (kmax as f64).sqrt() as i64 * 2 + 2;
    for m in -b..=b {
        for n in -b..=b {
            let k = m * m + m * n + n * n;
            if (k as usize) <= kmax { r[k as usize] += 1.0; }
        }
    }
    r
}
/// a(q) - 1 for 0 <= q < 1
fn a1(q: f64, r: &[f64]) -> f64 {
    let mut s = 0.0;
    let mut qk = 1.0;
    for k in 1..r.len() {
        qk *= q;
        if qk < 1e-300 { break; }
        s += r[k] * qk;
    }
    s
}
/// w1 a(p^e1) + w2 a(p^e2) - w3 a(p^e3) with w1/e1 + w2/e2 = w3/e3, directly and by the Poisson formula
fn combo(p: f64, w: [f64; 3], e: [f64; 3], r: &[f64]) -> (f64, f64) {
    let direct = w[0] * a1(p.powf(e[0]), r) + w[1] * a1(p.powf(e[1]), r) - w[2] * a1(p.powf(e[2]), r)
        + (w[0] + w[1] - w[2]);
    let s = -p.ln();
    let dual = |k: f64| (-4.0 * PI * PI / (3.0 * k * s)).exp();
    let pref = 2.0 * PI / (3f64.sqrt() * s);
    // the constant terms cancel exactly: w1/e1 + w2/e2 - w3/e3 = 0
    let poisson = pref * (w[0] / e[0] * a1(dual(e[0]), r) + w[1] / e[1] * a1(dual(e[1]), r)
        - w[2] / e[2] * a1(dual(e[2]), r));
    (direct, poisson)
}
fn check_lattices() -> bool {
    let t0 = Instant::now();
    let r = tri_counts(4000);
    let cases: [(&str, [f64; 3], [f64; 3]); 2] = [
        ("H84 honeycomb: a(p^2) + a(p^6) - 2 a(p^3)", [1.0, 1.0, 2.0], [2.0, 6.0, 3.0]),
        ("H85 kagome: 2 a(p^3) + a(p^12) - 3 a(p^4)", [2.0, 1.0, 3.0], [3.0, 12.0, 4.0]),
    ];
    let controls: [(&str, [f64; 3], [f64; 3]); 2] = [
        ("control: a(p^2) + a(p^7) - 2 a(p^3)", [1.0, 1.0, 2.0], [2.0, 7.0, 3.0]),
        ("control: 2 a(p^3) + a(p^13) - 3 a(p^4)", [2.0, 1.0, 3.0], [3.0, 13.0, 4.0]),
    ];
    let grid = 20000usize;
    let mut all = true;
    let mut out = String::new();
    for (name, w, e) in cases.iter() {
        let mut min_v = f64::INFINITY;
        let mut min_p = 0.0;
        let mut max_rel = 0.0f64;
        let mut nonpos = 0u32;
        for i in 1..grid {
            let p = i as f64 / grid as f64;
            if p > 0.995 { break; }
            let (d, po) = combo(p, *w, *e, &r);
            let v = if p < 0.7 { d } else { po };
            if (0.5..=0.8).contains(&p) { max_rel = max_rel.max(((d - po) / po).abs()); }
            if v <= 0.0 { nonpos += 1; }
            if v < min_v { min_v = v; min_p = p; }
        }
        let ok = nonpos == 0 && max_rel < 1e-8;
        all &= ok;
        out.push_str(&format!(
            "{{\"name\":\"{}\",\"ok\":{},\"non_positive_points\":{},\"smallest_value\":{:.6e},\"at_p\":{},\"largest_relative_gap_direct_vs_poisson_on_[0.5,0.8]\":{:.2e}}},",
            name, ok, nonpos, min_v, min_p, max_rel
        ));
    }
    let mut cf = 0;
    for (name, w, e) in controls.iter() {
        let mut neg = 0u32;
        for i in 1..grid {
            let p = i as f64 / grid as f64;
            if p > 0.9 { break; }
            if combo(p, *w, *e, &r).0 <= 0.0 { neg += 1; }
        }
        if neg > 0 { cf += 1; }
        out.push_str(&format!("{{\"name\":\"{}\",\"points_where_not_positive\":{}}},", name, neg));
    }
    out.pop();
    println!(
        "{{\"check\":\"H84, H85 on the grid p = i/20000, p <= 0.995\",\"kind\":\"FLOAT\",\"ok\":{},\"controls_failed\":{},\"controls_total\":2,\"detail\":[{}],\"seconds\":{:.1}}}",
        all, cf, out, t0.elapsed().as_secs_f64()
    );
    all && cf == 2
}

// ---------------------------------------------------------------------------------------------
// FLOAT 2: the zero of H83 (a)
// ---------------------------------------------------------------------------------------------
fn f_six(s: C, shift: f64) -> C {
    // -16 (1 - 2^(shift - s)) L(s) zeta(s-2) + 4 (1 - 2^(1-s)) zeta(s) L(s-2); shift = 3 in the statement
    let one = C::new(1.0, 0.0);
    let two = C::new(2.0, 0.0);
    let t1 = one.sub(C::rpow_neg(2.0, s.sub(C::new(shift, 0.0)))).mul(l_chi4(s)).mul(zeta(s.sub(two))).scale(-16.0);
    let t2 = one.sub(C::rpow_neg(2.0, s.sub(one))).mul(zeta(s)).mul(l_chi4(s.sub(two))).scale(4.0);
    t1.add(t2)
}
fn winding(center: C, radius: f64, shift: f64) -> i32 {
    let n = 4000;
    let mut total = 0.0;
    let mut prev = f_six(center.add(C::new(radius, 0.0)), shift);
    for k in 1..=n {
        let th = 2.0 * PI * k as f64 / n as f64;
        let cur = f_six(center.add(C::new(radius * th.cos(), radius * th.sin())), shift);
        let q = cur.div(prev);
        total += q.im.atan2(q.re);
        prev = cur;
    }
    (total / (2.0 * PI)).round() as i32
}
fn check_zero() -> bool {
    let t0 = Instant::now();
    // validation of the evaluators
    let z2 = (zeta(C::new(2.0, 0.0)).re - PI * PI / 6.0).abs();
    let l3 = (l_chi4(C::new(3.0, 0.0)).re - PI.powi(3) / 32.0).abs();
    let zm1 = (zeta(C::new(-1.0, 0.0)).re + 1.0 / 12.0).abs();
    let center = C::new(3.3149, 8.9535);
    let mut s = center;
    for _ in 0..40 {
        let h = 1e-6;
        let f = f_six(s, 3.0);
        let d = f_six(s.add(C::new(h, 0.0)), 3.0).sub(f_six(s.sub(C::new(h, 0.0)), 3.0)).scale(1.0 / (2.0 * h));
        s = s.sub(f.div(d));
    }
    let cert = C::new(3.314864430569251953850797934043, 8.953504442999017374108242782118);
    let gap = s.sub(cert).abs();
    let w = winding(center, 0.01, 3.0);
    let w_control_disk = winding(C::new(3.3149, 8.5), 0.01, 3.0);
    let w_control_shift = winding(center, 0.01, 2.0);
    let ok = gap < 1e-9 && w == 1 && z2 < 1e-12 && l3 < 1e-12 && zm1 < 1e-12 && (s.sub(center)).abs() < 0.01;
    let cf = (w_control_disk != 1) as u32 + (w_control_shift != 1) as u32;
    println!(
        "{{\"check\":\"H83 (a): zero of the Z^6 function near 3.3149 + 8.9535 i\",\"kind\":\"FLOAT\",\"ok\":{},\"newton_root\":[{:.12},{:.12}],\"distance_to_the_certified_zero\":{:.2e},\"residual\":{:.2e},\"winding_number_radius_0.01\":{},\"evaluator_errors\":{{\"zeta(2)\":{:.1e},\"L(3,chi_-4)\":{:.1e},\"zeta(-1)\":{:.1e}}},\"controls_failed\":{},\"controls_total\":2,\"controls\":\"winding number on the disk centred 3.3149 + 8.5 i: {}; with 2^(2-s) in place of 2^(3-s): {}\",\"seconds\":{:.1}}}",
        ok, s.re, s.im, gap, f_six(s, 3.0).abs(), w, z2, l3, zm1, cf, w_control_disk, w_control_shift,
        t0.elapsed().as_secs_f64()
    );
    ok && cf == 2
}

// ---------------------------------------------------------------------------------------------
// MULTIPRECISION: the tail of the asymptotic formula at the eight points of H88 (and the six of H87)
// Unsigned floating point with n limbs of 64 bits, value = m * 2^e, every operation truncated.
// There is NO error bound here: about 700 bits more than the cancellation needs, as in h88.py.
// ---------------------------------------------------------------------------------------------
#[derive(Clone)]
struct Bf {
    m: Vec<u64>,
    e: i64,
}
fn bit_len(l: &[u64]) -> usize {
    for i in (0..l.len()).rev() {
        if l[i] != 0 { return 64 * i + (64 - l[i].leading_zeros() as usize); }
    }
    0
}
fn shl(l: &[u64], s: usize, out_len: usize) -> Vec<u64> {
    let mut r = vec![0u64; out_len];
    let (ws, bs) = (s / 64, (s % 64) as u32);
    for i in 0..l.len() {
        let idx = i + ws;
        if idx < out_len { r[idx] |= l[i] << bs; }
        if bs > 0 && idx + 1 < out_len { r[idx + 1] |= l[i] >> (64 - bs); }
    }
    r
}
fn shr(l: &[u64], s: usize, out_len: usize) -> Vec<u64> {
    let mut r = vec![0u64; out_len];
    let (ws, bs) = (s / 64, (s % 64) as u32);
    for i in 0..out_len {
        let idx = i + ws;
        if idx < l.len() {
            r[i] = l[idx] >> bs;
            if bs > 0 && idx + 1 < l.len() { r[i] |= l[idx + 1] << (64 - bs); }
        }
    }
    r
}
impl Bf {
    fn zero(n: usize) -> Bf { Bf { m: vec![0; n], e: 0 } }
    fn is_zero(&self) -> bool { self.m.iter().all(|&x| x == 0) }
    fn n(&self) -> usize { self.m.len() }
    /// normalise to n limbs with the top bit set (truncation towards zero)
    fn make(l: &[u64], e: i64, n: usize) -> Bf {
        let b = bit_len(l);
        if b == 0 { return Bf::zero(n); }
        let want = 64 * n;
        if b <= want { Bf { m: shl(l, want - b, n), e: e - (want - b) as i64 } }
        else { Bf { m: shr(l, b - want, n), e: e + (b - want) as i64 } }
    }
    fn from_u64(k: u64, n: usize) -> Bf { Bf::make(&[k], 0, n) }
    fn from_f64(x: f64, n: usize) -> Bf {
        let bits = x.to_bits();
        let ex = ((bits >> 52) & 0x7ff) as i64;
        assert!(x > 0.0 && ex != 0 && ex != 0x7ff);
        Bf::make(&[(bits & ((1u64 << 52) - 1)) | (1u64 << 52)], ex - 1075, n)
    }
    /// the value is below 2^top (and at least 2^(top-1) when it is not zero)
    fn top(&self) -> i64 { self.e + 64 * self.n() as i64 }
    fn scale2(&self, k: i64) -> Bf { Bf { m: self.m.clone(), e: self.e + k } }
    fn ge(&self, o: &Bf) -> bool {
        if o.is_zero() { return true; }
        if self.is_zero() { return false; }
        if self.e != o.e { return self.e > o.e; }
        for i in (0..self.n()).rev() {
            if self.m[i] != o.m[i] { return self.m[i] > o.m[i]; }
        }
        true
    }
    fn mul(&self, o: &Bf) -> Bf {
        let n = self.n();
        if self.is_zero() || o.is_zero() { return Bf::zero(n); }
        let mut p = vec![0u64; 2 * n];
        for i in 0..n {
            let a = self.m[i] as u128;
            if a == 0 { continue; }
            let mut carry = 0u128;
            for j in 0..n {
                let v = a * (o.m[j] as u128) + p[i + j] as u128 + carry;
                p[i + j] = v as u64;
                carry = v >> 64;
            }
            p[i + n] = carry as u64;
        }
        Bf::make(&p, self.e + o.e, n)
    }
    fn mul_small(&self, k: u64) -> Bf {
        let n = self.n();
        let mut p = vec![0u64; n + 1];
        let mut carry = 0u128;
        for i in 0..n {
            let v = (self.m[i] as u128) * (k as u128) + carry;
            p[i] = v as u64;
            carry = v >> 64;
        }
        p[n] = carry as u64;
        Bf::make(&p, self.e, n)
    }
    fn div_small(&self, k: u64) -> Bf {
        let n = self.n();
        let mut q = vec![0u64; n + 1]; // quotient of m * 2^64 by k
        let mut rem = 0u128;
        for i in (0..=n).rev() {
            let limb = if i == 0 { 0 } else { self.m[i - 1] };
            let cur = (rem << 64) | limb as u128;
            q[i] = (cur / k as u128) as u64;
            rem = cur % k as u128;
        }
        Bf::make(&q, self.e - 64, n)
    }
    fn add(&self, o: &Bf) -> Bf {
        let n = self.n();
        if self.is_zero() { return o.clone(); }
        if o.is_zero() { return self.clone(); }
        let (hi, lo) = if self.e >= o.e { (self, o) } else { (o, self) };
        let l = shr(&lo.m, (hi.e - lo.e) as usize, n);
        let mut s = vec![0u64; n + 1];
        let mut carry = 0u128;
        for i in 0..n {
            let v = hi.m[i] as u128 + l[i] as u128 + carry;
            s[i] = v as u64;
            carry = v >> 64;
        }
        s[n] = carry as u64;
        Bf::make(&s, hi.e, n)
    }
    /// self - o for self >= o
    fn sub(&self, o: &Bf) -> Bf {
        let n = self.n();
        if o.is_zero() { return self.clone(); }
        assert!(self.ge(o), "sub: negative result");
        let mut a = vec![0u64; n + 1];
        a[1..].copy_from_slice(&self.m);
        let mut ol = vec![0u64; n + 1];
        ol[1..].copy_from_slice(&o.m);
        let b = shr(&ol, (self.e - o.e) as usize, n + 1);
        let mut borrow = false;
        for i in 0..=n {
            let (x, b1) = a[i].overflowing_sub(b[i]);
            let (y, b2) = x.overflowing_sub(borrow as u64);
            a[i] = y;
            borrow = b1 || b2;
        }
        assert!(!borrow, "sub: negative result");
        Bf::make(&a, self.e - 64, n)
    }
    fn to_f64(&self) -> f64 {
        if self.is_zero() { return 0.0; }
        let n = self.n();
        let mant = self.m[n - 1] as f64 + if n > 1 { self.m[n - 2] as f64 / 18446744073709551616.0 } else { 0.0 };
        mant * 2f64.powi((self.e + 64 * (n as i64 - 1)) as i32)
    }
}
/// a - b as a double, whatever the sign
fn diff_f64(a: &Bf, b: &Bf) -> f64 { if a.ge(b) { a.sub(b).to_f64() } else { -(b.sub(a).to_f64()) } }
/// 1/sqrt(a) by Newton's iteration y <- y (3 - a y^2) / 2, started from the double value
fn rsqrt(a: &Bf) -> Bf {
    let n = a.n();
    let three = Bf::from_u64(3, n);
    let mut y = Bf::from_f64(1.0 / a.to_f64().sqrt(), n);
    let iters = ((64 * n) as f64 / 50.0).log2().ceil() as usize + 2;
    for _ in 0..iters {
        let v = a.mul(&y).mul(&y);
        y = y.mul(&three.sub(&v)).scale2(-1);
    }
    y
}
fn atan_inv(q: u64, n: usize) -> Bf {
    let bits = 64 * n as i64;
    let mut p = Bf::from_u64(1, n).div_small(q);
    let (mut pos, mut neg) = (Bf::zero(n), Bf::zero(n));
    let mut k = 0u64;
    loop {
        let term = p.div_small(2 * k + 1);
        if term.is_zero() || term.top() < -bits - 8 { break; }
        if k % 2 == 0 { pos = pos.add(&term) } else { neg = neg.add(&term) }
        p = p.div_small(q * q);
        k += 1;
    }
    pos.sub(&neg)
}
fn big_pi(n: usize) -> Bf { atan_inv(5, n).mul_small(16).sub(&atan_inv(239, n).mul_small(4)) }
/// exp(x) for x >= 0: Taylor series of x / 2^m with x / 2^m < 1/2, then m squarings
fn big_exp(x: &Bf) -> Bf {
    let n = x.n();
    let bits = 64 * n as i64;
    let m = (x.top() + 1).max(0);
    let y = x.scale2(-m);
    let mut sum = Bf::from_u64(1, n);
    let mut term = Bf::from_u64(1, n);
    let mut j = 1u64;
    loop {
        term = term.mul(&y).div_small(j);
        if term.is_zero() || term.top() < -bits - 8 { break; }
        sum = sum.add(&term);
        j += 1;
    }
    for _ in 0..m { sum = sum.mul(&sum); }
    sum
}
/// exp(-1/nn) = sum of the even terms minus sum of the odd terms of the Taylor series
fn big_exp_neg_inv(nn: u64, n: usize) -> Bf {
    let bits = 64 * n as i64;
    let (mut even, mut odd) = (Bf::from_u64(1, n), Bf::zero(n));
    let mut term = Bf::from_u64(1, n);
    let mut j = 1u64;
    loop {
        term = term.div_small(nn).div_small(j);
        if term.is_zero() || term.top() < -bits - 8 { break; }
        if j % 2 == 1 { odd = odd.add(&term) } else { even = even.add(&term) }
        j += 1;
    }
    even.sub(&odd)
}
fn gcd(a: i128, b: i128) -> i128 { if b == 0 { a.abs() } else { gcd(b, a % b) } }
/// exact c_0..c_kmax as reduced fractions: c_k = [sum_j C(k,j) 11^(k-j) g_j] / (60^k k!)
fn tail_coefficients(num: i128, kmax: usize) -> Vec<(i128, i128)> {
    let binom = |n: usize, k: usize| -> i128 { (0..k).fold(1i128, |acc, i| acc * (n - i) as i128 / (i as i128 + 1)) };
    let mut g: Vec<i128> = Vec::new();
    for k in 0..=kmax {
        let mut v = num.pow(2 * k as u32);
        for j in 1..=k { v -= 2 * binom(2 * k, 2 * j) * 100i128.pow(j as u32) * g[k - j]; }
        g.push(v);
    }
    (0..=kmax)
        .map(|k| {
            let top: i128 = (0..=k).map(|j| binom(k, j) * 11i128.pow((k - j) as u32) * g[j]).sum();
            let den: i128 = 60i128.pow(k as u32) * (1..=k as i128).product::<i128>();
            let d = gcd(top, den);
            (top / d, den / d)
        })
        .collect()
}
struct TailPoint {
    j: u32,
    bits: usize,
    terms: usize,
    r6: f64, // (M - G - T_5) / t^6
    q4: f64, // (M - G - T_3) / t^4
}
fn tail_point(j: u32, c: &[(i128, i128)]) -> TailPoint {
    let nn: u64 = 10u64 << j; // t = 1/nn
    let bits = 256 * ((2374 * (1usize << j) / 1000 + 700) / 256 + 1);
    let n = bits / 64;
    let one = Bf::from_u64(1, n);
    let p = big_pi(n);
    let five = Bf::from_u64(5, n);
    let s5 = rsqrt(&five).mul_small(5);
    // M = sqrt(pi (5 + sqrt 5) nn / 10) exp(pi^2 nn / 60 + 11 / (60 nn)), since 2/(5 - sqrt 5) = (5 + sqrt 5)/10
    let a = p.mul(&s5.add(&five)).mul_small(nn).div_small(10);
    let pref = a.mul(&rsqrt(&a));
    let x = p.mul(&p).mul_small(nn).div_small(60).add(&Bf::from_u64(11, n).div_small(60).div_small(nn));
    let m = pref.mul(&big_exp(&x));
    // G = sum w_k, w_k = w_(k-1) q^k (1 + q^k)
    let q = big_exp_neg_inv(nn, n);
    let (mut qn, mut w, mut g) = (one.clone(), one.clone(), one.clone());
    let mut terms = 0usize;
    loop {
        terms += 1;
        qn = qn.mul(&q);
        w = w.mul(&qn.mul(&qn.add(&one)));
        g = g.add(&w);
        assert!(terms < 400_000);
        if qn.top() <= -2 && w.top() < -300 { break; } // q^k < 1/4 and the term below 2^-300
    }
    let part = |kmax: usize| -> (Bf, Bf) {
        let (mut pos, mut neg) = (Bf::zero(n), Bf::zero(n));
        for (k, &(num, den)) in c.iter().enumerate().take(kmax + 1) {
            let mut v = Bf::from_u64(num.unsigned_abs() as u64, n).div_small(den as u64);
            for _ in 0..k { v = v.div_small(nn); }
            if num >= 0 { pos = pos.add(&v) } else { neg = neg.add(&v) }
        }
        (pos, neg)
    };
    let (pos5, neg5) = part(5);
    let (pos3, neg3) = part(3);
    let nf = nn as f64;
    // M - G - T = (M + neg) - (G + pos)
    let r6 = diff_f64(&m.add(&neg5), &g.add(&pos5)) * nf.powi(6);
    let q4 = diff_f64(&m.add(&neg3), &g.add(&pos3)) * nf.powi(4);
    TailPoint { j, bits, terms, r6, q4 }
}
/// first number after the given markers, found one after the other (enough for the two result files)
fn number_after(text: &str, markers: &[&str]) -> Option<f64> {
    let mut pos = 0usize;
    for mk in markers { pos += text[pos..].find(mk)? + mk.len(); }
    let rest = &text[pos..];
    let start = rest.find(|ch: char| ch.is_ascii_digit() || ch == '-')?;
    let tail = &rest[start..];
    let end = tail
        .find(|ch: char| !(ch.is_ascii_digit() || ch == '.' || ch == '-' || ch == 'e' || ch == 'E' || ch == '+'))
        .unwrap_or(tail.len());
    tail[..end].parse().ok()
}
fn check_tail(results_path: &str) -> bool {
    let t0 = Instant::now();
    let c = tail_coefficients(3, 8);
    let stated: [(i128, i128); 9] = [
        (1, 1), (-3, 1), (57, 2), (-873, 2), (74555, 8), (-10217361, 40), (684086113, 80),
        (-189382318291, 560), (41472649672847, 2688),
    ];
    let coeff_ok = c.iter().zip(stated.iter()).all(|(a, b)| a == b);
    let cf = |k: usize| c[k].0 as f64 / c[k].1 as f64;
    let js: Vec<u32> = (6..=13).collect();
    let mut pts: Vec<TailPoint> = std::thread::scope(|sc| {
        let hs: Vec<_> = js.iter().map(|&j| { let cc = &c; sc.spawn(move || tail_point(j, cc)) }).collect();
        hs.into_iter().map(|h| h.join().expect("thread")).collect()
    });
    pts.sort_by_key(|p| p.j);
    let text = std::fs::read_to_string(results_path).unwrap_or_default();
    let mut worst6 = 0.0f64;
    let mut worst4 = 0.0f64;
    let (mut found6, mut found4) = (0u32, 0u32);
    let (mut fail_a, mut fail_b, mut fail_k3, mut fail_k2) = (Vec::new(), Vec::new(), Vec::new(), Vec::new());
    let mut rows = Vec::new();
    for p in &pts {
        let nn = (10u64 << p.j) as f64;
        let t = 1.0 / nn;
        let key = format!("\"1/{}\":", 10u64 << p.j);
        if let Some(v) = number_after(&text, &["\"R_j enclosures (rounded to 1e-6)\"", &key]) {
            found6 += 1;
            worst6 = worst6.max(((p.r6 - v) / v).abs());
        }
        if p.j <= 11 {
            if let Some(v) = number_after(&text, &["\"positive control against results/H87.json\"", &key, "\"H87\":"]) {
                found4 += 1;
                worst4 = worst4.max(((p.q4 - v) / v).abs());
            }
        }
        if (p.r6 - cf(6)).abs() > 2.0 * cf(7).abs() * t { fail_a.push(p.j); }
        if (p.r6 - cf(6) - cf(7) * t).abs() > 2.0 * cf(8).abs() * t * t { fail_b.push(p.j); }
        // K3: c_6 (1 + 1/1000) in the window of (b)
        if (p.r6 - cf(6) * 1.001 - cf(7) * t).abs() > 2.0 * cf(8).abs() * t * t { fail_k3.push(p.j); }
        // K2: c_5 = -30663603/120 in T_5, which moves R by (c_5 - c_5') / t = 96 / t
        if (p.r6 + 96.0 * nn - cf(6)).abs() > 2.0 * cf(7).abs() * t { fail_k2.push(p.j); }
        rows.push(format!("[{},{},{},{:.6},{:.9}]", p.j, p.bits, p.terms, p.r6, p.q4));
    }
    let wrong = tail_coefficients(1, 5); // control: cosh(y) in place of cosh(3y)
    let k4_differs = wrong[1] != stated[1];
    let controls_failed = (!fail_k3.is_empty()) as u32 + (!fail_k2.is_empty()) as u32 + k4_differs as u32;
    let ok = coeff_ok && found6 == 8 && found4 == 6 && worst6 < 1e-10 && worst4 < 1e-10 && fail_a.is_empty() && fail_b.is_empty();
    println!(
        "{{\"check\":\"H87, H88: M - G against the series of cosh(3y)/(2cosh(10y)-1), t = 1/640 .. 1/81920, own multiprecision arithmetic\",\"kind\":\"MULTIPRECISION\",\"ok\":{},\"coefficients_c0..c8_equal_the_stated_ones\":{},\"points_[j,bits,terms_of_G,(M-G-T5)/t^6,(M-G-T3)/t^4]\":[{}],\"certified_values_found_in_the_result_file\":[{},{}],\"largest_relative_gap_to_the_certified_R_j\":{:.2e},\"largest_relative_gap_to_the_certified_H87_values\":{:.2e},\"(a)_fails_at_j\":{:?},\"(b)_fails_at_j\":{:?},\"controls_failed\":{},\"controls_total\":3,\"controls\":\"c_6 (1 + 1/1000): (b) fails at j = {:?}; c_5 = -30663603/120: (a) fails at j = {:?}; cosh(y) in place of cosh(3y): c_1 = {}/{}\",\"note\":\"truncating arithmetic without error bound, about 700 guard bits; same series for G as the Python certificate, different code and number representation\",\"seconds\":{:.1}}}",
        ok, coeff_ok, rows.join(","), found6, found4, worst6, worst4, fail_a, fail_b, controls_failed, fail_k3, fail_k2,
        wrong[1].0, wrong[1].1, t0.elapsed().as_secs_f64()
    );
    ok && controls_failed == 3
}

// ---------------------------------------------------------------------------------------------
// FLOAT 4: monotonicity and real zeros for the Niemeier lattices (H71, H81)
// ---------------------------------------------------------------------------------------------
fn tau(nmax: usize) -> Vec<i128> {
    // eta^3 = sum (-1)^k (2k+1) q^(k(k+1)/2); Delta = q (eta^3)^8
    let mut sparse: Vec<(usize, i128)> = Vec::new();
    let mut k = 0usize;
    while k * (k + 1) / 2 <= nmax {
        sparse.push((k * (k + 1) / 2, if k % 2 == 0 { 2 * k as i128 + 1 } else { -(2 * k as i128 + 1) }));
        k += 1;
    }
    let mut a = vec![0i128; nmax + 1];
    a[0] = 1;
    for _ in 0..8 {
        let mut b = vec![0i128; nmax + 1];
        for &(e, c) in &sparse {
            for n in e..=nmax { b[n] += c * a[n - e]; }
        }
        a = b;
    }
    let mut t = vec![0i128; nmax + 2];
    for n in 0..=nmax { t[n + 1] = a[n]; }
    t
}
fn check_niemeier() -> bool {
    let t0 = Instant::now();
    let nmax = 20_000usize;
    let t = tau(nmax);
    let tau_ok = t[1] == 1 && t[2] == -24 && t[3] == 252 && t[4] == -1472 && t[5] == 4830 && t[6] == -6048
        && t[7] == -16744 && t[11] == 534612 && t[12] == -370944;
    let logs: Vec<f64> = (0..=nmax + 1).map(|n| if n == 0 { 0.0 } else { (n as f64).ln() }).collect();
    let tf: Vec<f64> = t.iter().map(|&x| x as f64).collect();
    let l_delta = |s: f64| -> f64 { (1..=nmax).rev().map(|n| tf[n] * (-s * logs[n]).exp()).sum() };
    let zr = |s: f64| zeta(C::new(s, 0.0)).re;
    let f = |s: f64| -zr(s) * zr(s - 11.0) / l_delta(s);
    // monotonicity on a grid of (9, 12)
    let grid = 3000usize;
    let mut prev = f(9.0 + 3.0 / (grid as f64 + 1.0));
    let mut decreasing = 0u32;
    let mut min_f = prev;
    for i in 2..=grid {
        let s = 9.0 + 3.0 * i as f64 / (grid as f64 + 1.0);
        let cur = f(s);
        if cur <= prev { decreasing += 1; }
        if cur < min_f { min_f = cur; }
        prev = cur;
    }
    // zeros: F(s) = (691 h - 2730)/2730
    let hs = [4u32, 5, 6, 7, 8, 9, 10, 12, 13, 14, 16, 18, 22, 25, 30, 46];
    let mut roots = Vec::new();
    for &h in &hs {
        let target = (691.0 * h as f64 - 2730.0) / 2730.0;
        let (mut lo, mut hi) = (9.0 + 1e-9, 12.0 - 1e-9);
        for _ in 0..200 {
            let mid = 0.5 * (lo + hi);
            if f(mid) < target { lo = mid } else { hi = mid }
        }
        roots.push((h, 0.5 * (lo + hi)));
    }
    let roots_ok = roots.iter().all(|&(_, s)| s > 9.0 + 1e-6 && s < 12.0 - 1e-6);
    // no zero for h = 0, 2, 3: Z_h < 0 on the grid
    let mut nonneg = 0u32;
    for &h in &[0u32, 2, 3] {
        for i in 1..=grid {
            let s = 9.0 + 3.0 * i as f64 / (grid as f64 + 1.0);
            let z = 65520.0 / 691.0 * zr(s) * zr(s - 11.0) + (24.0 * h as f64 - 65520.0 / 691.0) * l_delta(s);
            if z >= 0.0 { nonneg += 1; }
        }
    }
    // control: h = 4 must change sign on the grid
    let mut signs = (0u32, 0u32);
    for i in 1..=grid {
        let s = 9.0 + 3.0 * i as f64 / (grid as f64 + 1.0);
        let z = 65520.0 / 691.0 * zr(s) * zr(s - 11.0) + (24.0 * 4.0 - 65520.0 / 691.0) * l_delta(s);
        if z >= 0.0 { signs.0 += 1 } else { signs.1 += 1 }
    }
    let control_fails = signs.0 > 0 && signs.1 > 0;
    let ok = tau_ok && decreasing == 0 && min_f > 0.0 && roots_ok && nonneg == 0;
    let rs: Vec<String> = roots.iter().map(|(h, s)| format!("[{},{:.9}]", h, s)).collect();
    println!(
        "{{\"check\":\"H71, H81: F = -zeta(s) zeta(s-11)/L(Delta,s) increasing on (9,12); zeros for the 16 Coxeter numbers h >= 4; no zero for h = 0, 2, 3\",\"kind\":\"FLOAT\",\"ok\":{},\"tau_values_ok\":{},\"grid_points\":{},\"decreasing_steps\":{},\"smallest_F\":{:.3e},\"zeros_[h,s]\":[{}],\"points_with_Z_h>=0_for_h=0,2,3\":{},\"L(Delta,9)\":{:.9},\"L(Delta,12)\":{:.9},\"controls_failed\":{},\"controls_total\":1,\"controls\":\"'Z_4 < 0 on (9,12)' : {} points >= 0, {} points < 0\",\"seconds\":{:.1}}}",
        ok, tau_ok, grid, decreasing, min_f, rs.join(","), nonneg, l_delta(9.0), l_delta(12.0),
        control_fails as u32, signs.0, signs.1, t0.elapsed().as_secs_f64()
    );
    ok && control_fails
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let n_loesch: u64 = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(1_000_000_000);
    let n_six: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(1_000_000);
    let results: String = args.get(3).cloned().unwrap_or_else(|| {
        concat!(env!("CARGO_MANIFEST_DIR"), "/../../../docs/elenchus/autoresearch/results/H88.json").to_string()
    });
    let threads = std::thread::available_parallelism().map(|n| n.get()).unwrap_or(1).min(8);
    let mut all = true;
    all &= check_six(n_six);
    all &= check_lattices();
    all &= check_zero();
    all &= check_tail(&results);
    all &= check_niemeier();
    all &= check_loesch(n_loesch, threads);
    println!("{{\"all_checks_hold_and_all_controls_fail\":{}}}", all);
    if !all { std::process::exit(1); }
}

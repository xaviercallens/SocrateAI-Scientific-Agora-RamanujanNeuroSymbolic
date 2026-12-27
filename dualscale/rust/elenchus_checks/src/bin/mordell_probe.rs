//! Exploration probe, FLOAT (f64, no error bound): the formula proposed in
//! docs/elenchus/autoresearch/programme/PROGRAMME.md (statement P1),
//!
//!   psi1(e^-t) = M(t) [ phi0(-p^2) + ((sqrt 5 - 1)/2) p^(-4/5) phi1(-p^2) ] - e^(11t/60) J(t),   p = e^(-pi^2/t),
//!
//! with Ramanujan's fifth-order mock theta functions
//!   psi1(q) = sum q^(n(n+1)/2) (-q;q)_n,  phi0(q) = sum q^(n^2) (-q;q^2)_n,  phi1(q) = sum q^((n+1)^2) (-q;q^2)_n,
//!   M(t) = (2/(5 - sqrt 5))^(1/2) (pi/t)^(1/2) exp(pi^2/(60 t) + 11 t/60),
//!   J(t) = pi^(-1/2) int_R e^(-x^2) cosh(3 w x) / (2 cosh(10 w x) - 1) dx,  w = (t/15)^(1/2).
//!
//! This is not one of the kept statements and nothing here is certified: double precision, a trapezoid rule
//! whose error is estimated by e^(-2 pi d/h) (d the distance of the nearest pole) and not bounded. The probe
//! prints one JSON line and exits with code 1 unless the formula holds within the tolerance at every point and
//! every control fails.

use std::f64::consts::PI;

fn psi1(t: f64) -> f64 {
    let q = (-t).exp();
    let (mut s, mut qn, mut w) = (1.0f64, 1.0f64, 1.0f64);
    for _ in 1..100000 {
        qn *= q;
        w *= qn * (1.0 + qn);
        s += w;
        if w < 1e-19 * s && qn < 0.25 {
            break;
        }
    }
    s
}

/// (phi0(q), phi1(q)) for |q| < 1, q of either sign.
fn phi01(q: f64) -> (f64, f64) {
    let (mut s0, mut s1, mut prod) = (1.0f64, 0.0f64, 1.0f64);
    let mut n: i32 = 0;
    loop {
        s1 += q.powi((n + 1) * (n + 1)) * prod; // term n of phi1, with (-q;q^2)_n
        prod *= 1.0 + q.powi(2 * n + 1);
        n += 1;
        s0 += q.powi(n * n) * prod; // term n of phi0
        if q.abs().powi(n * n) < 1e-19 || n > 400 {
            return (s0, s1);
        }
    }
}

/// cosh(a y) / (2 cosh(10 y) - 1) for y >= 0, without overflow.
fn kernel(a: f64, y: f64) -> f64 {
    let y = y.abs();
    0.5 * ((-(10.0 - a) * y).exp() + (-(10.0 + a) * y).exp()) / (1.0 - (-10.0 * y).exp() + (-20.0 * y).exp())
}

fn mordell(t: f64, a: f64) -> f64 {
    let w = (t / 15.0).sqrt();
    let d = PI / (30.0 * w); // the nearest poles of the kernel are at x = +- i d
    let h = (d / 7.0).min(0.05);
    let n = (7.0 / h).ceil() as i64;
    let mut s = 0.0f64;
    for k in -n..=n {
        let x = h * k as f64;
        s += (-x * x).exp() * kernel(a, w * x);
    }
    s * h / PI.sqrt()
}

fn big_m(t: f64) -> f64 {
    (2.0 / (5.0 - 5f64.sqrt())).sqrt() * (PI / t).sqrt() * (PI * PI / (60.0 * t) + 11.0 * t / 60.0).exp()
}

/// (left side, right side, scale) with the constant c in front of phi1, the kernel cosh(a y) and the sign of
/// the argument of phi0 and phi1.
fn sides(t: f64, c: f64, a: f64, sign: f64) -> (f64, f64, f64) {
    let p = (-PI * PI / t).exp();
    let (f0, f1) = phi01(sign * p * p);
    let modular = big_m(t) * (f0 + c * f1 / p.powf(0.8));
    let integral = (11.0 * t / 60.0).exp() * mordell(t, a);
    let left = psi1(t);
    (left, modular - integral, modular.abs() + integral.abs() + left.abs())
}

fn main() {
    let golden = (5f64.sqrt() - 1.0) / 2.0;
    let ts = [64.0, 32.0, 16.0, 8.0, 4.0, 2.0, 1.0, 0.5, 0.25];
    let tol = 1e-11;
    let mut ok = true;
    let mut rows = Vec::new();
    let mut worst = 0.0f64;
    for &t in &ts {
        let (l, r, scale) = sides(t, golden, 3.0, -1.0);
        let rel = (l - r).abs() / scale;
        worst = worst.max(rel);
        ok = ok && rel <= tol;
        rows.push(format!("[{t},{l:.13},{r:.13},{rel:.2e}]"));
    }
    // controls: each must break the formula at one point at least
    let controls: [(&str, f64, f64, f64); 3] = [
        ("(sqrt 5 + 1)/2 in place of (sqrt 5 - 1)/2", (5f64.sqrt() + 1.0) / 2.0, 3.0, -1.0),
        ("cosh(w x) in place of cosh(3 w x)", golden, 1.0, -1.0),
        ("phi0(p^2), phi1(p^2) in place of phi0(-p^2), phi1(-p^2)", golden, 3.0, 1.0),
    ];
    let mut failed = 0;
    let mut detail = Vec::new();
    for (name, c, a, sign) in controls {
        let bad = ts.iter().filter(|&&t| {
            let (l, r, scale) = sides(t, c, a, sign);
            (l - r).abs() / scale > tol
        }).count();
        if bad > 0 {
            failed += 1;
        }
        detail.push(format!("\"{name}: breaks at {bad} of {} points\"", ts.len()));
    }
    let all = ok && failed == controls.len();
    println!(
        "{{\"probe\":\"P1: psi1 against the two functions phi0, phi1 at -p^2 and the integral with kernel cosh(3y)/(2cosh(10y)-1)\",\"kind\":\"FLOAT\",\"ok\":{ok},\"tolerance_relative_to_the_sum_of_the_three_sizes\":{tol:e},\"largest_relative_gap\":{worst:.2e},\"points [t, psi1, right side, relative gap]\":[{}],\"controls_failed\":{failed},\"controls_total\":{},\"controls\":[{}],\"holds_and_all_controls_fail\":{all}}}",
        rows.join(","), controls.len(), detail.join(",")
    );
    std::process::exit(if all { 0 } else { 1 });
}

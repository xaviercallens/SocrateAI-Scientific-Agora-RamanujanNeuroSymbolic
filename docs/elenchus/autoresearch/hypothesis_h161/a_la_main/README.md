# H161, démonstration à la main

- `H161_demonstration_a_la_main.tex` : la preuve de `../PROOF.md` détaillée en français, niveau classes prépa (MP/MP*),
  avec les rappels, les calculs à la main modulo x^4 et une section sur Lean 4. Compiler avec
  `pdflatex H161_demonstration_a_la_main.tex` (deux fois).
- `H161_demonstration_a_la_main.pdf` : le document compilé (13 pages), versionné à la demande du propriétaire comme
  document supplémentaire, malgré `*.pdf` dans `.gitignore` (ajouté avec `git add -f`). Si le `.tex` change,
  recompiler et recommiter le PDF.
- `verif_main.py` : refait chaque calcul numérique du document en entiers exacts (`python verif_main.py`, sympy requis),
  y compris R1 à R6 depuis la relation de Weierstrass et les certificats (C1) à (C3). Sortie attendue : `ALL OK`.
- `H161Certificats.lean` : les identités polynomiales de la preuve (étapes 2, 3, 4 et les certificats (C1) à (C3)),
  vérifiées par Lean 4.33.0-rc2 sans Mathlib (`lean H161Certificats.lean`). Axiomes : propext, Classical.choice,
  Quot.sound. Pas de `sorry`, `axiom` ni `native_decide`. Ne contient ni le produit triple de Jacobi ni la relation
  de Weierstrass : ce n'est pas une preuve formelle de H161.

Rédigé le 2026-12-29 par un agent IA ; non relu par un humain.

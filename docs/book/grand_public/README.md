# À la recherche du théorème oublié ? (livre grand public)

- `theoreme_oublie.tex` / `theoreme_oublie.pdf` : deuxième version (30 décembre 2026), 74 pages A5, en français.
  C'est une chasse au trésor racontée comme un journal de bord, d'août à décembre 2026 :
  - Ramanujan et Hardy, et le mystère de l'infini ;
  - les faux départs, les hallucinations et les corrections, tirés des commits du dépôt ;
  - la méthode, et le risque des IA qui ne sont pas assez rigoureuses ;
  - la psychologie des mathématiciens ;
  - les cinq théorèmes candidats (T1, T2, T5, T6, T8), ce qui les relie, et le test H169/H170 de la conjecture
    d'unification ;
  - les implications physiques, y compris l'infini et l'astrophysique, étiquetées direct / plausible / spéculatif /
    aucun ;
  - trois conjectures ouvertes, offertes aux lecteurs ;
  - une annexe par théorème : une preuve de niveau licence, des calculs à la main, du Python et la physique.
- Statut affirmé : « prouvé, introuvable dans les sources consultées ». Aucune revendication de nouveauté. Non relu par
  un humain.
- Convention de récit, annoncée dans l'avant-propos du livre :
  - les entrées datées viennent des commits ;
  - les messages du porteur du projet sont cités tels qu'il les a écrits ;
  - les entrées marquées d'une étoile sont des scènes reconstituées, imaginées par le narrateur ; elles ne contiennent
    aucun fait absent du reste du livre.
- `chapitres/`, `annexes/` : le texte, inclus par `theoreme_oublie.tex`.
- `code/` : les exemples Python imprimés dans les annexes (`series.py` et cinq vérifications). Se lancent depuis ce
  dossier avec `python t1_dissection.py`, etc. Chacun tourne en moins d'une minute et vérifie son énoncé sur 200 à
  300 coefficients.
- `figures/make_figures.py` : les sept figures, calculées et non simulées. Se lance depuis `figures/`.
  `commits_par_jour.txt` est la sortie de `git log --format=%ad --date=short` sur main, regroupée par jour.
- Compiler : `pdflatex theoreme_oublie.tex`, deux fois. Le PDF est versionné à la demande du propriétaire, malgré
  `*.pdf` dans `.gitignore`.
- Écrit par un agent IA (Claude) à la demande du porteur du projet. Le ton s'inspire de *Théorème vivant*
  (C. Villani), sans emprunt de texte.

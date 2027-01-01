# À la recherche du théorème oublié ? (livre grand public)

DOI : [10.5281/zenodo.25864073](https://doi.org/10.5281/zenodo.25864073) (quatrième version, publiée le 1er janvier 2027 ; relue trois fois par le porteur du projet ; en attente de relecture par des pairs).

- `theoreme_oublie.tex` / `theoreme_oublie.pdf` : cinquième version (janvier 2027), 118 pages A5, en français. Elle
  n'est pas sur Zenodo.
  C'est une chasse au trésor racontée comme un journal de bord, d'août à décembre 2026. Ajout de la cinquième
  version : trois vues du cahier perdu, une page de crédits des images et un chapitre « En mots simples » (le chemin d'une idée, puis un exemple chiffré pour chacun des cinq théorèmes candidats). Ajouts de la quatrième version :
  - une page d'entrée, « la carte aux trésors intellectuels » (douze stations), et une galerie « Le livre en images » ;
  - une dédicace du porteur du projet à sa femme, à ses enfants, et en mémoire de l'enfant qu'il était (texte proposé
    par l'agent, à réécrire avec ses mots) ; depuis le 1er janvier 2027, elle remercie aussi, à sa demande, Madame Mondini,
    Monsieur Baratchart et Pierre Bernhard ; le PDF versionné a été recompilé avec cette page, le PDF publié sur
    Zenodo (quatrième version) ne l'a pas ;
  - un épilogue, « La chasse continue » : nouvelles de ses autres travaux (optimalité frustrée, matière frustrée,
    double échelle et Navier–Stokes, le ciel), d'après ses propres documents, et les ponts avec ce livre ;
  - cinq figures (`figures/make_figures3.py`) : la carte, les hexagones durs (simulation de Monte-Carlo, donnée comme
    illustration), le schéma des empilements, le chemin de Bain recalculé ici, la double échelle.

  Ajouts de la troisième version :
  - la vie de Ramanujan et de Hardy, plus en détail ;
  - les nuits, la famille, la solitude et la pugnacité (chapitre « Tenir ») ;
  - l'école Elenchus de Navier–Stokes (dépôt MechanicaFluidorum, 39 leçons) ;
  - une partie « Le cahier retrouvé » : 133 pages relues, 812 / 35 / 667, la table de la page 49 ; pourquoi
    personne ne l'avait fait ; le trio Namagiri, Hardy (rama-check), Lean ;
  - un chapitre sur le dur, le mou et le miroir (tour 17, H171–H180, PR #53 non fusionnée) ;
  - un logo, des pastilles pour le chemin de pensée, une frise, deux portraits du domaine public, deux pages des
    carnets de Ramanujan, et sept nouvelles figures tirées des vraies données.

  Le livre contient aussi :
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
- Statut affirmé : « prouvé, introuvable dans les sources consultées ». Aucune revendication de nouveauté. Relu trois fois par le porteur du projet (mathématicien de formation, non de profession) le 31 décembre 2026 ; aucun
  mathématicien professionnel ne l'a relu ; en attente de relecture par des pairs.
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
- `figures/make_figures2.py` : les huit figures de la troisième version (miroir, dur et mou, cahier perdu, table de la
  page 49, tours du registre, heures des commits, frise). Ses données sont à côté de lui :
  - `miroir_fgh.json` = `results_fgh.json` du tour 17 ;
  - `cahier_perdu_registre.md` = `LEDGER_SUMMARY.md` ;
  - `registre_tours.csv` = statut et tour des 180 fichiers de résultat ;
  - `heures_commits.txt` = l'heure de chaque commit (main et tour 17).
- `images/` : deux portraits du domaine public, tirés de Wikimedia Commons :
  - `ramanujan_portrait.jpg` (fichier « Srinivasa Ramanujan - OPC - 1.jpg ») ;
  - `hardy.jpg` (fichier « Ghhardy@72.jpg »).

  Et deux pages des carnets de Ramanujan, copiées du dépôt :
  - `carnet3_p1.jpg`, depuis `data/ramanujan_notebooks/Notebook3/page1.jpg` ;
  - `carnet2_ch21_p1.jpg`, depuis `input/NoteBook2/chapterXXI/images/page1.jpg`.

  Et trois vues du cahier perdu, **sous une autre licence que le reste du livre** :
  - `cahier_f001.jpg`, `cahier_f050r.jpg`, `cahier_f086r.jpg` : folios 1, 50 et 86 recto ;
  - Trinity College, Cambridge, manuscrit Add.Ms.a.94.15, [bibliothèque
    Wren](https://mss-cat.trin.cam.ac.uk/manuscripts/uv/view.php?n=Add.Ms.a.94.15), téléchargées en janvier 2027 puis
    réduites à 1100 pixels de large ;
  - licence [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) : attribution, pas d'usage commercial. Elles
    sont exclues de la licence CC BY-SA 4.0 du livre.

  Le fac-similé Narosa du cahier perdu n'est pas reproduit.
- Compiler : `pdflatex theoreme_oublie.tex`, deux fois. Le PDF est versionné à la demande du propriétaire, malgré
  `*.pdf` dans `.gitignore`.
- Écrit par un agent IA (Claude) à la demande du porteur du projet. Le ton s'inspire de *Théorème vivant*
  (C. Villani), sans emprunt de texte.

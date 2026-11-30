## Interlude — Où sont peut-être les prochains trésors, et comment un enfant peut servir de boussole

Toute carte au trésor finit par un coin resté blanc. Dans l'annexe F, nous avons dessiné ce que contiennent les cartes du cahier perdu : 133 pages, 812 énoncés vérifiés sur 60 coefficients, 35 désaccords, 667 énoncés qui ne sont pas des identités de séries formelles. Ici, nous dessinons le coin qui reste blanc. Le chapitre a deux moitiés. La première s'adresse aux étudiants munis d'un ordinateur portable et d'un peu d'entêtement : une échelle de directions concrètes, du premier barreau (un après-midi suffit) au dernier (une carrière, peut-être). La seconde s'adresse à un jeune voyageur : comment un garçon de onze ans comme Alexis peut apprendre les mathématiques d'une façon que Ramanujan aurait reconnue, et comment l'orienter sans jamais l'orienter trop fort.

Trois étiquettes, nouvelles dans ce chapitre, disent l'honnêteté de chaque direction.

| Étiquette | Sens |
|---|---|
| **[Ouvert]** | Une question précise dont la réponse n'est pas établie dans ce dépôt ; elle peut être connue dans la littérature, et nous disons quand nous ne le savons pas. |
| **[Plausible]** | Il existe une raison, donnée dans le texte, d'attendre un résultat positif ; rien de plus. |
| **[Spéculation]** | Une direction séduisante mais fondée sur une analogie ; elle peut ne mener nulle part. |

Les étiquettes habituelles ([Lean ✓], [Théorème], [Calculé], ...) gardent leur sens. Deux rappels avant de partir. Les lectures des manuscrits ont été faites par des agents d'IA, et aucun humain ne les a relues ; un accord fini est un indice, pas une preuve. Et rien de ce qui suit ne dit que Ramanujan ait anticipé la physique : la théorie des cordes, citée ici ou là, n'a aucune confirmation expérimentale.

### Première moitié — Ce qu'il reste à trouver

**Le piège qui accompagne chaque barreau.** L'étudiant qui calcule une coïncidence sur 1000 chiffres ressent quelque chose qui ressemble à de la certitude. Ce n'est pas une preuve. Voici l'avertissement le plus net que nous connaissions, et il vient du cahier lui-même : l'expression en fraction continue de la page 48 s'accorde avec la vérité sur dix coefficients ($1,-1,2,-6,21,-79,311,-1266,5289,-22553,97760$), puis s'en écarte au onzième ($97760$ contre $97763$) (ligne `p048-06` du registre). Une lecture peut s'accorder sur dix termes et rester fausse. Chaque direction ci-dessous se termine par la même règle : **l'accord fait naître une conjecture, la preuve la clôt, et Lean n'est une preuve que pour l'énoncé exact qu'on lui a donné.**

#### Barreau 1 — Le corollaire sur les partitions à différences au moins 2 · [Ouvert] pour Lean · niveau : master

*La question.* Démontrer en Lean que le nombre de partitions de $N$ en parts différant d'au moins $2$ est égal au nombre de partitions de $N$ en parts $\equiv\pm1 \pmod 5$.

*Pourquoi c'est plausible.* C'est un théorème classique (Rogers–Ramanujan ; l'annexe G.1 en donne la preuve à la main et l'exemple $N=10$, six partitions de chaque côté). Ce qui existe en Lean, c'est la version en séries formelles, `rogers_ramanujan_one` et `rogers_ramanujan_two`, et l'identité de dénombrement `card_mod5_eq_sum_card_le`, qui compte les partitions en parts $\equiv\pm1$ comme une somme, sur $k$, de partitions de $N-k^2$ en parts $\le k$. Le travail analytique est donc fait. Il manque une bijection : à une partition $a_1>\dots>a_k$ à écarts $\ge2$, on associe la partition de $N-k^2$ en parts $\le k$ obtenue en retranchant $2(k-i)+1$ à $a_i$. Il faut trier et tenir la comptabilité des multi-ensembles, pas inventer de mathématiques nouvelles.

*Outils.* Lean 4, `Nat.Partition` de Mathlib, le script de dénombrement exact de l'annexe G.

*Succès.* Un théorème sans `sorry` et sans axiome ajouté, dont un lecteur sceptique lit l'énoncé en une ligne, puis `#print axioms` n'affichant que `propext`, `Classical.choice`, `Quot.sound`.

*Fausse alerte.* Une preuve d'un énoncé subtilement plus facile : une mauvaise borne sur $k$, ou « parts $\ge 1$ » là où la seconde identité demande « parts $\ge 2$ ». Testez l'énoncé Lean sur $N=10$ avant de lui faire confiance.

#### Barreau 2 — $p(5n+4)\equiv 0 \pmod 5$ pour tout $n$, sans hypothèse · [Ouvert] pour Lean · niveau : licence à master

*La question.* Supprimer les deux hypothèses de `ramanujan_mod5_of_euler_jacobi` : la forme produit de la série génératrice, et l'identité du cube de Jacobi $(q)_\infty^3=\sum_{k\ge0}(-1)^k(2k+1)q^{k(k+1)/2}$.

*Pourquoi c'est plausible.* La déduction est déjà formelle : dans $\mathbb Z/5$, $(q)^5_\infty\equiv(q^5;q^5)_\infty$, et le reste est un argument d'arithmétique sur $24N=20+u^2+3v^2$ (annexe G.3). Le livre dit où sont les pièces : la forme produit est dans Mathlib (`Nat.Partition.hasProd_genFun`), de même que le théorème pentagonal d'Euler pour $\prod(1-X^k)$. Il faut les assembler. Le cube de Jacobi n'est pas dans Mathlib ; une voie consiste à le tirer d'un produit triple de Jacobi, et le dépôt possède déjà `jtp_fin` au module 5, qui est un indice et non un raccourci.

*Succès.* Un théorème `p(5n+4) ≡ 0 [MOD 5]` pour tout `n`, avec un `#print axioms` propre.

*Fausse alerte.* Redémontrer l'énoncé fini avec une borne plus grande. `ramanujan_mod5_upto250` est déjà un énoncé fini, et une borne plus grande n'ajoute rien mathématiquement : elle ralentit seulement le noyau. Un contrôle [Calculé] jusqu'à n'importe quelle borne est un indice, jamais le théorème.

#### Barreau 3 — Modulo 7 et modulo 11, pour tout $n$ · [Ouvert] pour Lean · niveau : master

*La question.* Démontrer $7\mid p(7n+5)$ et $11\mid p(11n+6)$ pour tout $n$.

*Pourquoi c'est plausible.* Ce sont des théorèmes classiques ; le dépôt a des énoncés Lean jusqu'à l'indice $250$ (`ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`) et du matériel à la main seulement pour $5$ (l'exercice G.5.2 demande le cas $7$). La preuve modulo $7$ est plus difficile que celle modulo $5$, car il faut combiner le cube de Jacobi avec une identité supplémentaire ; modulo $11$ l'est davantage encore. *Nous citons de mémoire l'existence de preuves classiques et leur forme ; le lecteur doit les vérifier dans la littérature avant de s'y appuyer.*

*Outils.* La même machinerie qu'au barreau 2 ; le registre Lean des $p(n)$ modulo $m$ comme banc d'essai.

*Succès.* Le même.

*Fausse alerte.* Croire que le motif « $p(\ell n+r)\equiv0$ » vaut pour tout nombre premier $\ell$. Pour $13$, $17$, $19$ et $23$, aucun résidu $r$ ne donne $\ell\mid p(\ell n+r)$ sur les quarante premières valeurs de $n$ ([Calculé] pour ce livre, entiers exacts). C'est un contrôle fini : il réfute l'idée pour ces premiers-là et ne dit rien des autres ; que $5$, $7$, $11$ soient les seuls premiers à avoir une congruence de cette forme simple est un théorème que nous citons de mémoire. Un portable le montre en une minute, et c'est justement pour cela qu'on le garde ouvert.

#### Barreau 4 — Les pages non lues et les neuf désaccords ouverts · [Ouvert] · niveau : licence à recherche

*La question.* Le registre liste 35 désaccords. `IDENTIFICATIONS.md` en juge 26 comme des lapsus de la page et en laisse 9 comme lectures non tranchées ; parmi eux `p017-04` (identités de type troisième ordre à exposants fractionnaires), `p018-05` et `p018-06` (lignes de brouillon sur la dissection d'ordre cinq), `p060-01`, et `p044-14`, une fraction continue qui se développe en $1-x+x^3-x^6+x^8-x^9-\cdots$ et s'écarte de la série des nombres triangulaires en $x^8$. Lesquels sont des lapsus de la page, lesquels des erreurs de lecture de l'encre, et lesquels, s'il en est, des énoncés vrais que nous n'avons pas encore écrits correctement ?

Et aussi : parmi les 667 énoncés « non vérifiés », beaucoup sont de la prose, des tableaux ou des asymptotiques ; certains ne le sont pas. Les tableaux des pages 65 à 68, 72, 73, 83, 84 et 86 ne sont pas identifiés ; les séries exponentielles des pages 97 à 101 et 132 (nombre de termes nécessaires pour obtenir l'entier le plus proche) ne sont pas vérifiées ; et `MATHEMATICS.md` note que la plupart des volumes d'Andrews–Berndt n'ont pas été ouverts : « attribué », dans le registre, veut dire attribué de mémoire.

*Pourquoi c'est plausible.* Un désaccord n'a que trois explications : Ramanujan s'est trompé, la transcription est fausse, ou l'énoncé est vrai sous une forme que personne n'a trouvée. L'expérience du domaine dit que les deux premières dominent. Le décompte du registre le dit aussi : 26 sur 35.

*Outils.* Le registre (`python3 tools/lost_notebook/validate_ledger.py p017 p018`), une personne ayant accès au fac-similé publié, et les volumes d'Andrews–Berndt. Un lecteur humain est exactement ce qui manque au registre.

*Succès.* Un désaccord reclassé avec une raison, une page non lue transformée en énoncé vérifié, ou une source connue citée qui règle déjà le cas.

*Fausse alerte.* La classique, signalée sur chaque ligne : **une lecture choisie parce qu'elle fait s'accorder le calcul n'est pas une preuve en faveur de cette lecture.** Le registre les liste (`p009-05` à `-11`, `p013-05`, `p020-14`, ...). L'étudiant qui « corrige » un exposant jusqu'à ce que la série colle a mesuré sa propre habileté, pas celle de Ramanujan.

#### Barreau 5 — Fonctions thêta simulées d'ordre 5 et 7, et modularité simulée · [Plausible] · niveau : master à recherche

*La question.* La dernière lettre, de 1920, énumère des fonctions thêta simulées (« mock theta ») d'ordres 3, 5 et 7 ; la page 19 du cahier commence un $F(q^{1/7})$ laissé inachevé. Existe-t-il une relation d'ordre 7 qui joue pour $F(q^{1/7})$ le rôle que la page 20 joue pour l'ordre 5 ? Le registre ne contient aucune relation d'ordre sept, et `MATHEMATICS.md` le consigne comme une **[Conjecture]** sur le manuscrit, non comme une affirmation mathématique.

*Pourquoi c'est plausible.* En 2002, Sander Zwegers, dans sa thèse d'Utrecht dirigée par Don Zagier, a montré que les fonctions thêta simulées de Ramanujan sont les parties holomorphes de formes modulaires réelles-analytiques de poids $1/2$ (confirmé en ligne). En 2010, Kathrin Bringmann et Ken Ono, dans les *Annals of Mathematics*, ont montré que la fonction génératrice du rang de Dyson, spécialisée en des racines de l'unité, est la partie holomorphe d'une forme de Maass faible (confirmé en ligne). C'est un cadre dans lequel des énoncés du genre de ceux du cahier peuvent se comprendre et se démontrer, et une page inachevée est une question que ce cadre peut trancher.

*Outils.* L'arithmétique exacte des $q$-séries (le `qcheck.py` du registre), les résultats d'ordre 5 en Lean (`p019_05_mod_q60`, ...) comme modèle, et la littérature sur les complétions de Zwegers.

*Succès.* Une relation d'ordre sept, démontrée dans la littérature ou à la main, qui correspond au développement inachevé ; ou un énoncé précis disant qu'aucune relation de la forme attendue n'existe.

*Fausse alerte.* Une coïncidence sur les soixante premiers coefficients de deux séries de même croissance. Les coefficients des fonctions thêta simulées varient lentement, et des suites à variation lente s'accordent plus souvent qu'on ne le croit. Comparez toujours avec un témoin, comme le livre l'a fait pour le crank modulo $5$ avec `neg_ctrl_crank_nonuniform_mod5_p3`.

#### Barreau 6 — Moonshine de Mathieu, trous noirs quantiques, formules exactes de type Rademacher · [Spéculation] pour tout résultat nouveau ; les faits alentour relèvent de la littérature · niveau : recherche

*La question.* Les formes modulaires simulées de Ramanujan sont proches parentes de deux objets de la théorie moderne. D'abord, en 2010, Tohru Eguchi, Hirosi Ooguri et Yuji Tachikawa ont observé que le genre elliptique d'une surface K3 se décompose en dimensions de représentations irréductibles du groupe de Mathieu $M_{24}$, et ont écrit que la raison en est un mystère (confirmé en ligne : *Experimental Mathematics*, 2011). Ensuite, en 2012, Atish Dabholkar, Sameer Murthy et Don Zagier, dans « Quantum black holes, wall crossing and mock modular forms » (arXiv 1208.4074), ont montré que les fonctions génératrices des dégénérescences de certains trous noirs quantiques sont modulaires simulées, et ont cité les fonctions thêta simulées de Ramanujan parmi la classe qu'ils couvrent (confirmé en ligne). Existe-t-il, pour de telles fonctions, une formule exacte de type Rademacher, une série convergente pour les coefficients, comme pour $p(n)$ ?

*Pourquoi c'est une spéculation.* Parce que tout pas au-delà de « ce sont des parents » est un programme de recherche, pas un lemme. L'histoire de la fonction de partition au chapitre 5 est un dénombrement d'états pour un cas modèle ; celle de Dabholkar–Murthy–Zagier est un dénombrement pour des trous noirs supersymétriques précis à l'intérieur de la théorie des cordes, qu'aucune expérience ne confirme. **Nous ne disons pas que Ramanujan ait anticipé quoi que ce soit de cela.** Il comptait des entiers.

*Outils.* La lecture d'abord : les trois articles ci-dessus, l'exposé de Zagier sur les formes modulaires simulées, le chapitre 8 de ce livre. Le calcul ensuite.

*Succès.* Pour un étudiant : reproduire un tableau numérique de l'article et comprendre pourquoi les coefficients croissent ainsi (l'encadré du chapitre 8). Pour un chercheur : ce que le domaine saura utiliser.

*Fausse alerte.* Croire qu'un mot de physique, « entropie », « trou noir », dans un titre donne à un énoncé mathématique un sens physique. Un théorème Lean sur $\ln p(n)$ ne dit rien de la nature.

#### Barreau 7 — Une Machine de Ramanujan, avec sa preuve en prime · [Plausible] · niveau : licence à master

*La question.* En 2021, Gal Raayoni et ses collègues du Technion ont décrit dans *Nature* (vol. 590) la Machine de Ramanujan : des algorithmes (une recherche par rencontre au milieu et une descente de gradient) qui engendrent des conjectures de formules en fractions continues pour des constantes fondamentales. Certaines conjectures ont été démontrées depuis, d'autres restent ouvertes (confirmé en ligne). Que se passe-t-il si l'on ajoute une dernière étape que l'original n'a pas : prendre une formule proposée par la machine et tenter d'en faire un énoncé Lean doté d'une preuve exacte ? Pour une fraction continue $b_0+\cfrac{a_1}{b_1+\cfrac{a_2}{b_2+\cdots}}$ à $a_n,b_n$ polynomiaux, les réduites $p_n/q_n$ satisfont une récurrence linéaire, et Lean peut vérifier exactement la récurrence et la vitesse de convergence. L'identification de la limite avec la constante est la partie difficile.

*Pourquoi c'est plausible.* Le dépôt possède déjà le genre d'énoncé à imiter : `rr_cf_6_matches_H_over_G_16`, un contrôle fini de la fraction continue de Rogers–Ramanujan, et le cahier contient des fractions continues aux pages 27 et 43 à 49.

*Outils.* Le code public de la Machine de Ramanujan, `mpmath` pour 1000 chiffres, Lean pour la récurrence.

*Succès.* Une conjecture de la Machine démontrée ou réfutée sous une forme qu'un noyau Lean accepte.

*Fausse alerte.* Un accord sur 100 chiffres dans une famille explorée parmi des millions de candidats. Avec assez de candidats, une coïncidence à 20 ou 30 chiffres est attendue par hasard. Montez la barre à 1000 chiffres, puis, parce que les chiffres ne sont pas une preuve, exigez la preuve.

#### Barreau 8 — Une bibliothèque publique · [Plausible] · niveau : licence, en équipe

*La question.* Les pièces formalisées (Rogers–Ramanujan en séries formelles, le théorème $q$-binomial, le produit triple de Jacobi fini, les tables de partitions) pourraient-elles devenir une bibliothèque que d'autres importent ? Pour l'instant, `RogersRamanujan.lean`, `PartitionResidues.lean` et `PartitionMod5.lean` sont compilés à la main et ne sont pas dans la construction de `DualScale.lean` (annexe G.4). Les ajouter à l'intégration continue, documenter chaque théorème en mots simples et proposer les lemmes généraux à Mathlib serait une vraie contribution, surtout d'ingénierie.

*Succès.* Les fichiers dans la construction, au vert ; un README qu'un étudiant de première année sait suivre ; une demande de fusion que les mainteneurs de Mathlib acceptent.

*Fausse alerte.* Une bibliothèque dont les théorèmes sont vrais et dont personne ne sait lire les énoncés. À l'annexe D, nous demandions que chaque énoncé se lise en une minute. La même règle s'applique ici.

#### Barreau 9 — Ce qu'un étudiant peut faire avec un portable cette semaine · [Ouvert] au meilleur sens du mot · niveau : licence

Voici un petit programme, sans autre prérequis que la patience.

1. **Reproduire le registre pour une page.** `python3 tools/lost_notebook/validate_ledger.py p087` revérifie la page des résidus de $p(n)$ ; l'exécution complète prend environ 25 minutes. Lisez la transcription dans `pages/p087.md` à côté du contrôle dans `checks/p087.py`, et demandez-vous : quelle ligne mettrais-je en doute ?
2. **Trouver une nouvelle coïncidence numérique.** Prenez deux $q$-séries que vous construisez vous-même, à exposants issus d'une famille comme les nombres triangulaires ou $n^2$, et comparez-les sur 60 coefficients. Notez ce que vous avez essayé, échecs compris.
3. **La vérifier sur 1000 chiffres** si elle met en jeu des réels, ou **sur 2000 coefficients** si c'est une série, en entiers exacts (le `int` de Python est exact ; `fractions.Fraction` est exact ; `float` ne l'est pas).
4. **Essayer de la démontrer.** Même si vous échouez, vous comprendrez pourquoi le théorème que vous espériez redécouvrir est connu.
5. **Chercher.** Les consultations de l'OEIS de `SEQUENCES.md` consignent ce que nous avons trouvé en faisant cela pour les pages 1 à 88. Une coïncidence déjà dans la littérature n'est pas un échec : c'est la reconstruction réussie d'un résultat connu, exactement ce que Ramanujan a fait en redécouvrant les identités de Rogers sans avoir vu l'article de Rogers.
6. **Écrire le piège.** Une phrase : quel contrôle fini ai-je fait, et que faudrait-il à l'énoncé infini ?

*Le succès* d'un étudiant n'est pas une découverte. C'est un cahier propre, avec les échecs dedans.

#### L'échelle en résumé

| Barreau | Direction | Étiquette | Niveau |
|---|---|---|---|
| 1 | Bijection « différences $\ge2$ », en Lean | [Ouvert] | master |
| 2 | $p(5n+4)\equiv0$ mod 5, inconditionnel, en Lean | [Ouvert] | licence–master |
| 3 | Mod 7 et mod 11, tout $n$ | [Ouvert] | master |
| 4 | Neuf désaccords non tranchés, pages non lues | [Ouvert] | licence–recherche |
| 5 | Thêta simulées d'ordre 5 et 7, modularité simulée | [Plausible] | master–recherche |
| 6 | Moonshine, trous noirs quantiques, formules exactes | [Spéculation] | recherche |
| 7 | Machine de Ramanujan et Lean | [Plausible] | licence–master |
| 8 | Une bibliothèque publique | [Plausible] | licence, équipe |
| 9 | Votre propre cahier | [Ouvert] | licence |

### Seconde moitié — L'enfant comme boussole

Nous arrivons à la raison d'être de ce livre. Alexis a onze ans. Nous voudrions dire ce qu'un bon adulte peut faire pour un enfant comme lui, et nous devons d'abord au lecteur une précaution.

**Ce qu'est cette moitié, et ce qu'elle n'est pas.** C'est un conseil, assemblé à partir d'études publiées et de biographies, chaque étude étant nommée et chaque limite dite. Ce n'est pas une affirmation sur le fonctionnement de l'esprit de Ramanujan, et rien en neurosciences n'*explique* Ramanujan : personne n'a de données sur un homme mort en 1920, et nous ne posons aucun diagnostic posthume sur qui que ce soit. Ce n'est pas non plus une affirmation médicale ou psychologique sur Alexis ni sur aucun enfant. **Chaque enfant est différent.** Si quelque chose ici ne convient pas à votre enfant, c'est le conseil qui a tort.

#### Ce que dit la recherche (et jusqu'où lui faire confiance)

- **L'espacement.** Nicholas Cepeda et ses collègues (*Psychological Bulletin*, 2006) ont réuni 839 mesures issues de 317 expériences dans 184 articles et trouvé que le meilleur intervalle entre deux séances d'étude croît avec le temps pendant lequel on veut se souvenir : plus l'horizon est lointain, plus l'écart doit être grand. *Lecture pratique :* un peu, de nouveau quelques jours plus tard, vaut mieux qu'une longue soirée. *Limite :* les études portent surtout sur du matériel verbal et sur des adultes et des étudiants.
- **La récupération en mémoire.** Henry Roediger et Jeffrey Karpicke (*Psychological Science*, 2006) ont trouvé que se tester soi-même aide davantage la rétention à long terme que relire, bien que relire donne une meilleure impression ; l'avantage apparaissait après deux jours et après une semaine. *Lecture pratique :* fermer le livre et écrire ce dont on se souvient. *Limite :* des textes en prose et des étudiants d'université.
- **La curiosité.** Matthias Gruber, Bernard Gelman et Charan Ranganath (*Neuron*, 2014) ont montré, par imagerie cérébrale chez des adultes, que les informations dont on était curieux se retenaient mieux, y compris du matériel accessoire appris dans le même état, et que l'effet mobilisait les circuits de la récompense. *Lecture pratique :* laisser venir la question avant la réponse. *Limite :* des adultes volontaires, des questions de culture générale, un délai d'un jour ; cela ne montre pas qu'on puisse fabriquer la curiosité chez un enfant, et ce n'est pas l'explication d'un mathématicien.
- **Le sommeil.** Susanne Diekelmann et Jan Born (*Nature Reviews Neuroscience*, 2010) ont passé en revue des preuves que le sommeil soutient la consolidation de la mémoire. *Lecture pratique :* un enfant qui a travaillé une idée difficile doit dormir dessus, pas veiller avec elle.
- **L'état d'esprit de croissance.** Victoria Sisk et ses collègues (*Psychological Science*, 2018) ont analysé 273 études sur le lien entre état d'esprit de croissance et réussite (faible dans l'ensemble) et 43 études d'interventions (effet global petit, peut-être plus net chez des enfants en difficulté). *Lecture pratique :* ne comptez pas sur les slogans. « Tu peux t'améliorer » est une phrase gentille, pas une méthode. La méthode, c'est la pratique : espacée, remémorée, curieuse.
- **Le sens du nombre chez l'enfant.** *The Number Sense* de Stanislas Dehaene (1997 ; détails d'édition donnés de mémoire) décrit un sens approximatif de la quantité que les humains partagent avec les animaux et sur lequel les mathématiques scolaires s'appuient ; le support de cours que nous avons consulté le décrit comme gouverné par les rapports. Dans *How We Learn* (2020), il nomme quatre piliers de l'apprentissage : l'attention, l'engagement actif, le retour sur l'erreur et la consolidation. *Lecture pratique :* ces quatre mots font une bonne liste de contrôle pour toute séance. *Limite :* ce sont des synthèses d'un seul auteur, et l'on débat de ce que les classes peuvent en tirer.

Et trois livres non expérimentaux, qu'on lit comme des essais et non comme des preuves.

- **George Pólya, *How to Solve It*** (Princeton, 1945), distingue quatre phases : comprendre le problème, faire un plan, l'exécuter, revenir en arrière. Son meilleur conseil pour un enfant : *si tu ne peux pas résoudre le problème, résous d'abord un problème voisin plus facile.*
- **Paul Lockhart, « A Mathematician's Lament »**, écrit en 2002 et publié en livre en 2009, soutient que l'école enseigne les mathématiques comme des règles et non comme un art créatif. Beaucoup de mathématiciens l'admirent ; des critiques en contestent aussi les propositions pratiques. À lire comme une provocation.
- **Robert Kanigel, *The Man Who Knew Infinity*** (1991), raconte comment le jeune Ramanujan trouva le recueil de résultats de G. S. Carr et fut si absorbé par les mathématiques qu'il négligea ses autres matières et perdit sa bourse au Government College de Kumbakonam (d'après des sources secondaires ; nous n'avons pas relu Kanigel pour ce passage). C'est autant un avertissement qu'une inspiration : un don sans mentor a failli disparaître. Le mentor fut Hardy.

Ajoutons la leçon de Hardy, qui est celle du livre : deviner, puis démontrer. La valeur de l'erreur et la valeur de la preuve sont la même valeur vue des deux côtés.

#### Un chemin de douze mois pour un onze ans curieux

C'est une suggestion, pas un programme. Une séance de 30 à 45 minutes, deux ou trois fois par semaine, suffit largement. Sautez un mois ; permutez-en deux ; arrêtez celui qui ennuie. Chaque mois se termine par une page dans **le cahier**, parce que les cahiers de Ramanujan étaient le lieu où un esprit pouvait être brouillon sans pénalité. La règle du cahier : **les ratures se gardent.**

1. **Mois 1 — Les nombres comme des personnes.** Écrire 100 nombres, chacun avec une chose remarquée (comme Ramanujan « connaissait » 1729). 36 est un carré et un triangle ; 28 est la somme de ses diviseurs ; 64 est un carré et un cube. *Tâche précise :* trouver trois nombres qui sont à la fois carrés et triangulaires. (Réponse : $1, 36, 1225$.)
2. **Mois 2 — Les partitions à la main.** Avec des bonbons ou des pièces, lister toutes les façons d'écrire $4$ comme somme : $4,\ 3{+}1,\ 2{+}2,\ 2{+}1{+}1,\ 1{+}1{+}1{+}1$. Donc $p(4)=5$. Puis $p(5)=7$, $p(6)=11$. *Tâche précise :* construire le tableau $p(1),\dots,p(8)$ et comparer à $1,2,3,5,7,11,15,22$. Ne pas regarder la formule ; regarder le motif des différences.
3. **Mois 3 — Estimer et dessiner.** Avant tout calcul, deviner : combien de grains dans une tasse, combien de pas jusqu'à l'école. Puis vérifier. *Dessiner avant de démontrer :* dessiner $1+3+5+7$ en équerres emboîtées et voir que la somme des $n$ premiers impairs est $n^2$.
4. **Mois 4 — Nombres pentagonaux et triangulaires.** Dessiner des triangles de points ($1,3,6,10,\dots$) et des pentagones ($1,5,12,22,\dots$). *Tâche précise :* prolonger les deux listes à dix termes. Puis, en jeu, calculer le nombre de partitions par la récurrence d'Euler $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+\cdots$ jusqu'à $n=10$ et comparer avec le mois 2. (La récurrence est celle de l'exercice G.5.3 de l'annexe G.)
5. **Mois 5 — Premiers programmes.** Un parent ou un enseignant s'assoit à côté. *Tâche précise :* écrire un programme Python qui affiche les vingt premiers nombres triangulaires, puis un autre qui compte les partitions de $n\le 30$ par la récurrence. L'écran est un *outil pour vérifier ce que la main a deviné* ; il n'est pas la leçon.
6. **Mois 6 — Une recherche de taxi.** $1729=1^3+12^3=9^3+10^3$ est le plus petit nombre qui soit somme de deux cubes positifs de deux façons. *Tâche précise :* écrire un programme qui cherche de tels nombres jusqu'à $20000$ (le suivant est $4104$). Puis demander à l'enfant de parier avant de lancer : y en aura-t-il beaucoup ? (La célèbre réponse de Hardy à l'histoire du taxi mérite une place dans le cahier, avec la date.)
7. **Mois 7 — Collatz, avec une mise en garde.** Prendre un nombre ; s'il est pair le diviser par deux, s'il est impair le tripler et ajouter un. Atteint-on toujours $1$ ? Personne ne sait. *Tâche précise :* tabuler le nombre d'étapes pour $n\le 50$ et dessiner le motif. *Avertissement pour l'adulte :* c'est un problème ouvert. Dites-le, et dites que ne rien trouver est l'issue habituelle. C'est une leçon sur ce qu'un contrôle fini ne peut pas faire.
8. **Mois 8 — Carrés magiques.** Construire un carré $3\times3$ dont chaque ligne, colonne et diagonale somme à $15$. *Tâche précise :* trouver toutes les solutions avec les nombres de $1$ à $9$ (ce sont les rotations et symétries d'une seule). Pourquoi le centre doit-il être $5$ ? Viser un argument, pas un coup de chance.
9. **Mois 9 — Une première preuve par récurrence.** Montrer que $1+2+\cdots+n=n(n+1)/2$ avec des dominos qui tombent : le cas de base, et « si le $n$-ième tombe, le $(n+1)$-ième tombe ». *Tâche précise :* démontrer dans le cahier, par récurrence, que la somme des $n$ premiers impairs est $n^2$, et comparer avec le dessin du mois 3. Deux preuves d'un même fait, c'est déjà des mathématiques.
10. **Mois 10 — Un mini-jeu Lean.** Le Natural Number Game, de Kevin Buzzard et Mohammad Pedramfar, est un casse-tête dans le navigateur où l'on construit les entiers naturels à partir de rien et où l'on démontre $a+b=b+a$ par récurrence ; il existe désormais une version Lean 4 (confirmé en ligne). Buzzard dit lui-même que c'est une introduction douce et non un chemin vers la maîtrise. *Tâche précise :* le premier monde seulement, en deux ou trois séances. Laisser la machine dire « non » et laisser l'enfant découvrir que « non » est une information.
11. **Mois 11 — Être Ramanujan, puis être Hardy.** Choisir un motif du cahier (par exemple la dernière colonne du tableau des partitions modulo $5$, annexe G.3). *Être Ramanujan :* écrire l'observation, sans preuve. *Être Hardy :* demander « pourquoi ? » et écrire une phrase honnête qui commence par « Je ne sais pas encore pourquoi ». Résister à l'envie de l'adulte de fournir la preuve. La preuve peut venir plus tard.
12. **Mois 12 — Montrer à quelqu'un.** Enseigner la découverte préférée de l'enfant à un ami, une sœur, un grand-parent. Expliquer, c'est de la récupération en mémoire déguisée. Puis relire le cahier (dernière phase de Pólya : *revenir en arrière*) et marquer trois choses qui ont changé.

L'espacement est intégré : au mois 12, revenir à une chose du mois 2 et voir ce qu'il en reste.

#### Pour les parents et les enseignants : ce qu'il faut faire

- **Questionner plus que dire.** La meilleure question est « qu'as-tu remarqué ? ». La deuxième est « comment pourrait-on vérifier ? ».
- **Travailler avec l'enfant, et se tromper à voix haute.** Dire : « Je me suis trompé ; regarde comment je l'ai vu. »
- **Garder des séances courtes et régulières**, et s'arrêter quand l'enfant en voudrait encore (l'espacement et la curiosité y trouvent leur compte).
- **Fermer le livre, puis demander.** Se rappeler avant de relire, au début de la séance suivante : « de quoi te souviens-tu de la dernière fois ? »
- **Protéger le sommeil et le jeu.** La consolidation se fait quand l'enfant ne travaille pas.
- **Accueillir la mauvaise réponse.** C'est l'information la moins chère de la maison.
- **Garder une chose en dehors des mathématiques.** L'échec de Ramanujan à l'université rappelle qu'une seule passion peut coûter cher.

#### Ce qu'il ne faut pas faire

- **Ni pression ni comparaison.** Ni avec d'autres enfants, ni avec Ramanujan.
- **Pas d'étiquette de « génie ».** Elle rend la prochaine erreur effrayante. Félicitez la chose précise que l'enfant a faite.
- **Pas d'écran seul.** Un écran est excellent pour vérifier et médiocre pour remarquer. Un crayon, du papier, des bonbons et une règle.
- **Pas de course en avant.** Une notion comprise lentement vaut mieux que trois exécutées vite.
- **Pas de programme caché.** Si le projet est le rêve du parent et non l'intérêt de l'enfant, l'enfant le sentira.
- **Ne pas généraliser à partir d'un seul enfant.** Un chemin qui convient à un onze ans peut être mauvais pour le suivant.

### Lettre à Alexis, seconde partie

Alexis,

Je t'ai dit dans la première lettre ce que je fais devant mes écrans. Je voudrais maintenant te dire ce que j'espère que tu feras, et je commence par ce que je n'espère *pas*.

Je n'espère pas que tu deviennes mathématicien. Tu seras qui tu voudras, et je serai fier de toi dans tous les cas. Je n'espère pas que tu sois meilleur que personne. Ramanujan n'était pas meilleur que les autres ; il était différent, et sa différence a été utile parce qu'il ne l'a pas cachée.

Ce que j'espère est plus simple. Que tu tiennes un cahier, et que tu y écrives ce que tu remarques, même quand cela te semble bête. Que tu vérifies ce que tu remarques avec un crayon, puis peut-être avec un ordinateur, et que tu aimes le moment où le nombre sort autrement que tu ne l'attendais. Que tu dises « je me suis trompé » sans te sentir plus petit. Que, lorsqu'une chose marche sur dix chiffres, tu dises « joli » et demandes « mais pourquoi ? ». Que tu me dises quand quelque chose t'ennuie.

Il y a dans ce livre une chose cachée que tu as peut-être déjà trouvée, et une autre que tu n'as peut-être pas trouvée. Celle que tu n'as pas trouvée, la voici : dans le coin de la carte qui reste blanc, il y a une place pour toi, non parce que tu es spécial mais parce que toute carte a besoin de gens qui vont voir. Je ne sais pas ce que tu trouveras. Je sais que ce sera à toi.

Rien ne presse. Les formules ont attendu cent ans. Elles peuvent attendre que tu aies fini ton petit-déjeuner.

Ton père

### Ce que cet interlude n'affirme pas

- Il n'affirme pas qu'une des neuf directions réussira, ni qu'aucune n'a été traitée dans la littérature : nous n'avons pas ouvert la plupart des volumes publiés, et le lecteur doit chercher avant d'investir.
- Il n'affirme pas que Ramanujan ait anticipé la physique, que la théorie des cordes soit confirmée, ni que les neurosciences expliquent l'esprit de Ramanujan.
- Il ne fait aucune déclaration médicale ou psychologique sur Alexis ni sur personne, vivant ou mort.
- Chaque étude citée dans la seconde moitié a été confirmée par une recherche en ligne pendant la rédaction, et figure avec sa revue et son année dans `parts/next_checks.md` ; lorsque seule une source secondaire a été vue, ou que le détail vient de la mémoire, le texte le dit.

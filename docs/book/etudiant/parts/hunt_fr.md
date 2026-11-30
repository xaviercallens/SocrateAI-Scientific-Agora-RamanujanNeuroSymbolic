## Interlude — La chasse au trésor du carnet perdu

> *Une carte sans légende, un coffre parfois vide, quelques pièces qui se révèlent fausses : c'est ainsi que l'on lit un carnet qu'un mort a laissé dans une bibliothèque.*

Toute histoire de trésor commence par une carte. La nôtre commence par une liasse de feuilles volantes dans une bibliothèque de Cambridge, et elle se termine — elle ne se termine pas tout à fait — par un registre de 1514 lignes, une poignée de théorèmes vérifiés par une machine, et la liste des endroits où nous n'avons rien trouvé. Cet interlude raconte l'expédition comme elle s'est déroulée : ce que nous avons emporté, ce que nous avons déterré, ce qui s'est révélé être du plomb doré. Il est écrit comme un récit d'aventures, mais chaque affirmation y porte une étiquette, et les étiquettes sont les règles du jeu (elles sont expliquées dans l'Avant-propos : **[Lean ✓]**, **[Théorème]**, **[Physique]**, **[Conjecture]**, **[Faux]**, **[Calculé]**).

Un avertissement, avant de quitter le port. Les pages ont été *lues* par des agents d'IA, deux lecteurs par page, et **aucun humain n'a lu ces transcriptions**. Quand nous écrivons « la page dit », il faut entendre « nos lecteurs ont vu ». Une carte au trésor recopiée par un copiste nerveux reste une carte, mais on ne parie pas sa vie sur un chiffre.

> **Pour Alexis.** Un chasseur de trésors ne dit jamais « je l'ai trouvé » avant d'avoir creusé. Et quand le coffre est ouvert, il ne dit pas « c'est de l'or » avant d'avoir mordu la pièce. Ce chapitre a une règle : on creuse, puis on mord, et on écrit lequel des deux on a fait.

### 1. La carte

**Les feuilles.** Au printemps 1976, le mathématicien américain George Andrews, en visite à Cambridge, trouva dans la Wren Library de Trinity College une liasse de pages de la main de Ramanujan, au milieu des papiers de G. N. Watson. Elle était arrivée à Cambridge à partir des papiers de Robert Rankin, qui avait rassemblé des fragments de Ramanujan ; le détail du cheminement de la liasse varie légèrement selon les récits (l'article de Wikipédia sur le carnet et la présentation par Springer des volumes d'Andrews et Berndt s'accordent sur l'essentiel ; l'un des deux parle de 138 pages). On l'appelle le *carnet perdu*, bien que ce ne soit pas un carnet mais des feuilles volantes, écrites durant la dernière année de sa vie, après son retour en Inde (récit usuel, que nous n'avons pas confronté à une source primaire). La plupart de leur contenu concerne les $q$-séries et les *fonctions thêta factices* (*mock theta functions*). Les feuilles ont été publiées en fac-similé par Narosa en 1988 (*The Lost Notebook and Other Unpublished Papers*), et Andrews et Berndt leur ont depuis consacré un commentaire en plusieurs volumes.

**Ce que nous avons relu.** Nous avons travaillé sur le fac-similé de Narosa, qui compte, dans notre numérotation, **133 pages**, parmi lesquelles des lettres, des feuilles volantes et quelques pages imprimées (les pages 91, 92 et 133 sont imprimées, non manuscrites). À côté, **huit pages de lettres** que Ramanujan envoya à Hardy. Chaque page a été lue par un lecteur IA, puis relue sur l'image par un second, et chaque énoncé testable a reçu un calcul exact.

![](figures/f23_manuscript_pages.svg)

*Figure ? — Deux extraits des manuscrits, annotés par le code : un signe réécrit (Carnet perdu, p. 13) et un chiffre ambigu (lettres, p. 75). Lire est la première difficulté : ce qui est écrit n'est pas toujours ce qui est voulu.*

**La forme du territoire.** La carte est un registre, une ligne par énoncé, avec un statut :

- **vérifié jusqu'à $N$** : les deux membres, tels que lus, développés en arithmétique rationnelle exacte, coïncident sur leurs 60 premiers coefficients ;
- **désaccord** : ils diffèrent quelque part. Soit la lecture est fausse, soit la page l'est ;
- **non vérifié** : l'énoncé n'est pas une identité de séries (une table, une définition, une intégrale, un griffonnage) ou n'a pas pu être lu assez bien.

En chiffres : **1514 lignes — 812 vérifiées, 35 désaccords, 667 non vérifiées.** Dans 1413 lignes le second lecteur était d'accord avec le premier ; 68 ont été corrigées, 23 ajoutées, 10 contestées. Ces comptes viennent du résumé du registre généré par nos scripts (`LEDGER_SUMMARY`). Et première règle des chasseurs de trésors : *60 coefficients qui coïncident soutiennent une lecture et ne prouvent rien.* Deux séries différentes peuvent coïncider sur 60 termes.

![](figures/f22_notebook_ledger.svg)

*Figure ? — Le registre des 133 pages : entrées vérifiées, en désaccord et non vérifiées, par page et par type d'énoncé. À partir de la page 57, les non vérifiées sont majoritaires : tables, asymptotiques, prose.*

### 2. La besace : quatre outils et quatre moteurs

Une expédition vit ou meurt de son équipement. La nôtre avait quatre outils.

1. **Le registre en arithmétique exacte.** Chaque série est développée avec des entiers et des fractions, jamais avec des nombres flottants. Une identité vérifiée n'est pas « numériquement proche » : elle est égale, coefficient par coefficient, jusqu'à l'ordre testé.
2. **Lean.** Quand un énoncé est fini et précis, nous demandons à un assistant de preuve de le confirmer. Le noyau de Lean est un douanier incorruptible : il ne lit pas l'encre, il lit l'énoncé que nous avons tapé, et il est d'accord ou non. **[Lean ✓]** s'attache toujours à l'énoncé exact, jamais à ce qu'il suggère.
3. **Le second lecteur.** Chaque désaccord a été relu sur l'image par un second lecteur IA, qui a parfois corrigé le premier (68 fois) et parfois l'a contesté (10 fois).
4. **La littérature.** Chaque fois que possible, un résultat a été comparé à la source publiée qui l'énonce. Dans le vocabulaire de nos fichiers : *apparié* (nous avons lu la formule dans la source et comparé), *attribué* (nous avons trouvé une source sur le sujet exact mais n'avons pas comparé la formule), *de mémoire seulement*.

Et la carte vient avec une légende : *quatre moteurs* qui expliquent, à eux seuls, la plupart des pages (c'est le chapitre unificateur de `MATHEMATICS`).

- **Le produit triple de Jacobi** — une série thêta égale un produit. C'est le moteur derrière $\varphi$, $\psi$, $f(a,b)$ et le théorème des nombres pentagonaux.
- **Le produit quintuple** — une seconde formule de produit, de degré cinq, qui alimente les identités de niveau 5.
- **La transformation de Heine et les paires de Bailey** — elles échangent une série à paramètre contre une autre ; c'est là que sont placées les familles de « transformations à deux et trois paramètres » des pages 1 à 16 et 30 à 42 (par attribution : aucune entrée n'a été dérivée ici de ces outils).
- **La transformation modulaire — et ce qui échoue.** Un quotient d'êta se transforme joliment sous $\tau\mapsto -1/\tau$. Une fonction thêta factice, non : elle est presque modulaire, et l'écart est précisément ce qui la rend intéressante.

![](figures/f21_concept_map.svg)

*Figure ? — Le fil du livre : des partitions d'Euler à la formule de Cardy et aux fonctions thêta factices, avec les chapitres concernés.*

### 3. Les trésors : dix coffres

Nous avons ouvert les coffres dans l'ordre des pages. Pour chacun : l'indice sur la page, la clé (comment nous avons vérifié), ce qu'il y avait dedans, et, s'il y en a un, le piège.

#### Coffre 1 — La page du crank (page 58)

**L'indice.** La page 58 développe le produit $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ jusqu'à $q^{21}$. Le coefficient de chaque $q^n$ est un polynôme symétrique en $x$, et Ramanujan l'écrit comme un *produit de petits facteurs* en les quantités $a_k = x^k+x^{-k}$. Personne n'avait encore défini le *crank* d'une partition : cela viendra en 1988 (Andrews et Garvan, *Bulletin of the AMS*), après une idée de Dyson en 1944 (*Eureka*). La page contient la série génératrice d'un objet qui n'existait pas encore.

**La clé.** En Lean, un polynôme symétrique est une liste d'entiers, et le produit suit la règle $a_ia_j = a_{i+j}+a_{|i-j|}$.

**Dedans.** Les théorèmes `crank_1`, …, `crank_21` disent que le coefficient calculé à partir de la définition égale le produit écrit sur la page. Deux recoupements ancrent la définition : en $x=1$ les coefficients sont les nombres $p(n)$ (`crank_at_one`), et ils satisfont la récurrence de la dérivée logarithmique (`crank_logDeriv`, pour $n\le21$). **[Lean ✓]** (énoncés finis).

**Le piège.** Pour $n=21$, la page, telle qu'encrée, est fausse : `crank_21_inked_false`. Sur un agrandissement, le cinquième facteur est encré $(a_5+a_4+a_2+a_1+1)$, sans $a_3$. Avec $a_3$ rétabli, l'identité est exacte. Un lapsus de plume, ou une ligne serrée contre le bord inférieur de la page ? Les deux sont possibles ; le théorème Lean dit seulement que la ligne telle qu'encrée n'est pas le coefficient (les termes constants valent 44 et 48). **[Faux]** pour la ligne telle qu'encrée.

> **Pour Alexis.** Imagine qu'une carte au trésor contienne une erreur d'un caillou : « dix pas depuis le chêne » aurait dû être « onze ». La carte reste merveilleuse. Le trésor est toujours là, un pas plus loin. Et la machine peut dire exactement quel pas était faux.

![](figures/f17_crank_equidistribution.svg)

*Figure ? — Le crank répartit les partitions de $5k+4$ et de $11k+6$ en classes de même taille ; le rang le fait pour $5k+4$ mais pas pour $11k+6$ (dénombrements exacts, $n\le99$).*

#### Coffre 2 — Les tables de la page 61 : les nombres barrés

**L'indice.** La page 61 contient neuf listes d'entiers $n$ : les valeurs pour lesquelles le coefficient $\lambda_n$ de la série du crank vaut $0$, $1$, $-1$, … modulo un petit polynôme. Ramanujan les a écrites sans commentaire. Ce sont des brouillons de neuf des dix tables étudiées par Berndt, Chan, Chan et Liaw (2005).

**La clé.** Nous avons calculé $\lambda_n$ exactement jusqu'à $n=320$ et comparé (l'étude publiée allait jusqu'à $n=500$). Les listes de la page portent les conditions modulo $a_2$ et modulo $a_1-1$.

**Dedans.** Les effectifs des listes coïncident avec les effectifs publiés (47, 27, 27, etc.), avec trois exceptions qui font tout l'intérêt. D'abord, dans la liste des $n$ tels que $\lambda_n=-1$, **le nombre 214 manque** (190 est suivi directement de 222), et l'étude publiée note la même omission. **[Calculé]**

**Le cadeau.** Dans deux des listes, Ramanujan avait écrit des nombres puis les avait barrés : 115, 123, 139, 155 dans l'une, 17 et 23 dans l'autre. Le calcul complet montre que **les nombres barrés étaient corrects** : ils appartiennent aux listes. Ramanujan a écrit un énoncé vrai, a douté, et l'a rayé. Nous ne savons pas pourquoi. **[Calculé]** (une constatation sur l'encre, non sur sa pensée).

#### Coffre 3 — La table de la fraction continue : deux cases fausses sur deux cents

**L'indice.** La page 49 tabule les coefficients $u_n$ et $v_n$, pour $n=1$ à $100$, de la fraction continue de Rogers–Ramanujan et de son inverse. Ce sont des nombres qui croissent en alternant de signe, et la table en compte deux cents.

**La clé.** Les coefficients sont ceux de produits infinis ; en Lean, `rrU_table` et `rrV_table` les donnent tous pour $n\le100$ (la troncature du produit est démontrée exacte).

**Dedans.** Toutes les cases sont correctes sauf deux. L'encre porte $u_{98}=-59$ là où le coefficient exact est $-58$ (une boucle fermée à hampe droite : pas un chiffre surchargé, disent nos lecteurs), et $v_{94}=-123$ là où le coefficient est $-137$. Les théorèmes `rrU_inked_iff` et `rrV_inked_iff` disent que $u_{98}$ et $v_{94}$ sont les *seules* cases de la table où la valeur encrée diffère de la vraie. Ces deux cases corrigées, les 60 coefficients testés coïncident. **[Lean ✓]** (fini ; portant sur la lecture des cases).

**Le piège.** Un lecteur qui voudrait croire que Ramanujan ne se trompait jamais serait tenté de « relire » 59 comme 58. Notre second lecteur a refusé : l'encre ne le permet pas. Une lecture choisie parce qu'elle fait coïncider le calcul n'est pas une preuve pour le glyphe.

> **Pour Alexis.** Deux erreurs sur deux cents nombres, calculés au crayon, sans calculatrice. Si tu faisais deux erreurs sur deux cents multiplications, ton professeur serait stupéfait.

#### Coffre 4 — Les deux identités qui ont donné son nom à la fraction

**L'indice.** La fraction continue des pages 46 à 50 est construite à partir des deux fonctions de Rogers–Ramanujan
$$G(q)=\sum_{n\ge0}\frac{q^{n^2}}{(q;q)_n},\qquad H(q)=\sum_{n\ge0}\frac{q^{n^2+n}}{(q;q)_n}.$$
Leur quotient, avec le facteur $q^{1/5}$, est la fraction continue. Les identités $G(q)=1/(q,q^4;q^5)_\infty$ et $H(q)=1/(q^2,q^3;q^5)_\infty$ sont la clé de voûte : les entrées $B$ et $C$ de la page 20 deviennent $f(-q^5)G$ et $f(-q^5)H$.

**La clé.** Une preuve. L'Annexe G démontre la première identité à la main ; le dépôt démontre les deux en Lean.

**Dedans.** **[Lean ✓]** `rogers_ramanujan_one` et `rogers_ramanujan_two`, dans l'anneau des séries formelles sur $\mathbb Z$, sans `sorry`, sans axiome ajouté (fichier `Elenchus/LostNotebook/RogersRamanujan.lean`, environ 1700 lignes, Mathlib seul). La route est l'autre route classique, par une identité finie entre polynômes (le théorème $q$-binomial `qb_thm`, l'identité de Schur sous la forme d'Andrews `L0_eq_Fa`, `L1_eq_Fa`, un produit triple de Jacobi fini `jtp_fin`), puis un passage à la limite coefficient par coefficient. Le même fichier dénombre : le nombre de partitions de $N$ en parts $\equiv\pm1\pmod5$ égale $\sum_k$ (partitions de $N-k^2$ en parts $\le k$) (`card_mod5_eq_sum_card_le`).

**Ce que le coffre ne contient pas.** La forme combinatoire « parts différant d'au moins 2 » n'est pas démontrée en Lean ; la forme analytique pour $|q|<1$ non plus. Et les trois modules de cette édition ne sont pas importés par le fichier principal de la bibliothèque, si bien que l'intégration continue ne les compile pas. Ils ont été compilés à la main.

![](figures/f19_rr_partitions.svg)

*Figure ? — Deux dénombrements exacts et indépendants (parts différant d'au moins 2 ; parts congrues à 1 ou 4 modulo 5) coïncident pour $n=1$ à $100$ ; à droite, le cas $n=10$.*

#### Coffre 5 — Les fonctions thêta factices d'ordre 5 (pages 19 à 23)

**L'indice.** La page 19 énonce des relations comme
$$\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n}=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{5m^2}}{(q,q^4;q^5)_\infty}-2\Phi(q^2),\qquad \Phi(q)=-1+\sum_{n\ge0}\frac{q^{5n^2}}{(q;q^5)_{n+1}(q^4;q^5)_n}.$$
Elles relient une série « factice » à un quotient de fonctions thêta et à une seconde série $\Phi$ de la même famille.

**La clé.** Développement exact à 60 termes (**[Calculé]**) ; comparaison avec l'équation (0.1) de l'article de Hickerson et Mortenson de 2014, où le même énoncé figure ; et, en Lean, égalité des 60 premiers coefficients (`p019_05_mod_q60`, `p019_06_mod_q60`, `p019_03_mod_q60`, `p019_04_mod_q60`, `p060_03_id_mod_q60`).

**Dedans.** La page énonce ce qui est devenu les *conjectures des fonctions thêta factices*, démontrées par Hickerson (*Inventiones Mathematicae*, 1988), et par une autre méthode par Folsom (2008). Les énoncés avaient aussi été montrés équivalents entre eux par Andrews et Garvan (1989). **[Théorème]** (publié). En Lean, seulement les 60 premiers coefficients : **[Lean ✓]** *(60 termes, pas l'identité)*.

**Le piège.** Dans cette famille, le symbole $\phi$ désigne *des fonctions différentes selon les pages* : $\phi_6$ page 13, $\phi_{10}$ page 9, $1+\Phi$ page 18, $\Phi$ page 20 (les indices et les majuscules sont de nous, non de la page). Un lecteur qui l'oublie démontre des théorèmes faux avec des symboles vrais.

#### Coffre 6 — La dernière lettre : ordre 3, ordre 7 et la loi de croissance

**L'indice.** Dans la dernière lettre, Ramanujan définit des fonctions comme $f(q)=1+\frac{q}{(1+q)^2}+\frac{q^4}{(1+q)^2(1+q^2)^2}+\cdots$ et affirme que le coefficient de $q^n$ dans $f(q)$ est, à une exponentielle plus petite près,
$$(-1)^{n-1}\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}.$$
Il ajoute des relations comme $2\phi(-q)-f(q)=f(q)+4\psi(-q)=$ un quotient de fonctions thêta.

**La clé.** Développement exact des deux membres des relations à 60 termes (`p130-08`, `p130-09`) ; coefficients exacts comparés à la formule (`p130-02`) ; en Lean, `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16`, `mock5_chi0_eq_2F0_sub_phi0_neg_16`, `mock6_phi_psi_rho_sigma_exact_16`, `mock7_F0_F1_F2_exact_16` (16 premiers coefficients).

**Dedans.** Les deux membres des relations coïncident à 60 termes. Les coefficients et la formule : $-18520$ contre $-18532{,}89$ pour $n=100$, et $-2660008$ contre $-2660175{,}04$ pour $n=200$ **[Calculé]**. Une formule exacte précise, de type Rademacher, a été démontrée par Bringmann et Ono (*Inventiones*, 2006), après que Zwegers (thèse, Utrecht, 2002) a montré ce que sont ces fonctions : des morceaux de formes modulaires non holomorphes, « complétées » par une correction. **[Théorème]** (publié).

![](figures/f18_mock_theta_growth.svg)

*Figure ? — Les coefficients de la fonction thêta factice $f(q)$ : signes alternés et croissance comparée à l'asymptotique de la dernière lettre (accord numérique).*

> **Pour Alexis.** Dans sa dernière lettre, Ramanujan disait avoir trouvé une nouvelle sorte de fonctions, et il en donnait des exemples sans preuve de ce qu'elles étaient. Personne n'a su dire précisément ce qu'elles sont avant la thèse de Zwegers en 2002 : un indice peut attendre plus de quatre-vingts ans sa clé.

#### Coffre 7 — Les coefficients de $1/E_6$ (page 104)

**L'indice.** Avec $E_6=1-504\sum\sigma_5(n)q^n$, Ramanujan étudie $\sum p_nq^n=1/E_6$ et, page 104, tabule treize valeurs, de $p_0=1$, $p_1=504$, $p_2=270648$ jusqu'à
$$p_{12}=524663917940510191509934144603104.$$

**La clé.** Une récurrence, $p_n=504\sum_{k=1}^n\sigma_5(k)p_{n-k}$, et une évaluation exacte.

**Dedans.** **[Lean ✓]** `e6InvCoeff_recurrence`, `e6InvCoeff_table`, `e6InvCoeff_twelve` (énoncés finis). Les treize valeurs telles que lues sont les coefficients exacts ; deux groupes de chiffres pâles ont été lus avec les valeurs calculées sous les yeux, ce qui affaiblit la preuve sur l'encre à cet endroit, non le théorème Lean sur les nombres. En dessous, il additionne six termes d'une série d'exponentielles et obtient $p_{12}$ exactement : un test numérique de six termes, non une vérification de la série. Qu'une telle série soit exacte pour les coefficients de $1/E_6$ est un théorème publié (Hardy et Ramanujan, *Proc. London Math. Soc.*, 1918 ; les formules du carnet perdu de cette famille sont traitées par Berndt, Bialek et Yee, 2002), que nos fichiers citent sans l'avoir ouvert.

#### Coffre 8 — La lettre sur les puissances quatrièmes : une identité et un nombre

**L'indice.** Les pages 93 à 96 proposent de remplacer $1+2x+2x^{16}+2x^{81}+\cdots$ (sommes de puissances quatrièmes) par une série bâtie sur la forme $\mu^2+\mu\nu+\nu^2$. La ligne clé est
$$\mu^4+\nu^4+(\mu+\nu)^4=2\bigl(\mu^2+\mu\nu+\nu^2\bigr)^2.$$
Teste-la en $\mu=\nu=1$ : $1+1+16=18=2\cdot9$.

**La clé.** L'identité est démontrée dans tout anneau commutatif, et une recherche finie est remplacée par un argument.

**Dedans.** **[Lean ✓]** `fourth_powers_identity` ; et `seventyNine_not_sum_18_fourth_powers` : 79 n'est pas somme de 18 puissances quatrièmes d'entiers naturels (et `seventyEight_not_sum_le_17_fourth_powers` : 78 n'est pas somme de 17). Comme $79=4\cdot2^4+15\cdot1^4$ est somme de 19, c'est un petit coin serré du problème de Waring. La réduction aux valeurs 0, 1, 2 est démontrée, non supposée.

**Le piège.** La page énonce ensuite des termes asymptotiques $T_1,\dots,T_{12}$. Les termes $T_2$ à $T_6$ passent un test numérique ; $T_{12}$, tel que lu, non (la page porte $(13/48)^{s/2}$ et $\tan^{-1}(2/3)$ là où le calcul donne $(5/24)^{s/2}$ et $\tan^{-1}(1/3)$). Lapsus, mauvaise lecture, ou ligne barrée ? Question ouverte.

#### Coffre 9 — Les tables de résidus (pages 87 à 89) et les congruences

**L'indice.** Trois pages d'une table à cinq colonnes : $p(n)$ modulo 2, 3, 5, 7, 11, pour $n$ jusqu'à 200, avec des décomptes. Dans les colonnes de 5, 7 et 11, les entrées en $n=5k+4$, $7k+5$, $11k+6$ valent toujours 0 : les congruences de Ramanujan.

**La clé.** Chaque case lisible de la transcription a été comparée à la valeur exacte de $p(n)$ ; Lean la vérifie.

**Dedans.** **[Lean ✓]** `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` : les 506 cases lisibles sont des résidus vrais. Aussi `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` : les trois congruences jusqu'à l'indice 250. Pour tout $n$ : `ramanujan_mod5_of_euler_jacobi`, **conditionnel** à deux hypothèses (la forme produit de la série des partitions et l'identité du cube de Jacobi) non démontrées en Lean. La preuve inconditionnelle est classique et donnée à la main dans l'Annexe G.3.

**Ce qui n'est pas dans le coffre.** La page 89 n'a que 27 cases lisibles sur 250 ; la colonne de la page 88 a d'abord été transcrite avec la table calculée sous les yeux. Lean vérifie que chaque résidu listé *est* le vrai, non que le manuscrit le *montre*.

![](figures/f20_residues_heatmap.svg)

*Figure ? — $p(n)$ modulo 5, 7 et 11 pour $n=0$ à 240 ; les colonnes $5k+4$, $7k+5$, $11k+6$ sont toujours nulles.*

#### Coffre 10 — Les fausses pièces : les lettres

**L'indice.** Les huit pages de lettres contiennent des identités et des énoncés asymptotiques.

**La clé.** Évaluation numérique à haute précision (30 à 50 chiffres), puis, quand c'est possible, un énoncé en Lean.

**Dedans.** Les items marqués « illisibles » dans la première édition étaient lisibles : les erreurs étaient les nôtres (un signe factoriel lu comme un chiffre, un 2 lu comme un 3). Page 75, item (4), le coefficient dominant est $2$ et non $3$, donc la formule de Ramanujan est correcte. L'item (2) se lit $\theta=\tfrac13+\tfrac4{135(x+k)}$ avec $k$ compris entre $\tfrac8{45}$ et $\tfrac2{21}$ : pour chaque entier $x$ de 1 à 1000, le $k(x)$ calculé est strictement entre les deux, et Lean démontre les six premiers cas (`ono75_item2_case_one` à `ono75_item2_case_six`). **[Lean ✓]** (cas particuliers)

**Les fausses pièces.** Quatre items sont lisibles et faux tels qu'écrits : page 73 item (7) (un $\sinh$ là où un $\cosh$ donne l'égalité à 40 chiffres) ; page 73 item (8) (le membre de droite a le mauvais signe : `ramanujan73_item8_literal_false`) ; page 70/71 item III (3) (une approximation écrite comme une égalité) ; page 75 item (7) (un entier le plus proche : `ono75_item7_nearest_integer_literal_false`). **[Faux]** tels qu'écrits, et consignés tels qu'écrits : personne ne doit les corriger en silence. C'est tout le sens de la chasse.

### 4. Ce que dit la carte entière

Quand tous les indices sont posés côte à côte, une forme apparaît. C'est le travail du chapitre unificateur : **chaque famille présente dans le registre est placée dans un seul cadre avec une seule notation**, et les familles se rangent sous les quatre moteurs de la section 2 — fonctions thêta et quotients d'êta ; identités de Rogers–Ramanujan et leur fraction continue ; fonctions thêta partielles et fausses ; fonctions thêta factices par ordre (3, 5, 6, 7, 10) ; rang et crank ; séries d'Eisenstein et coefficients de $1/E_4$, $1/E_6$ ; séries de Lambert ; asymptotiques et méthode du cercle. Un script de 40 tests de cohérence, chacun combinant des énoncés d'au moins deux pages, donne 40 PASS et 0 FAIL (et 4 contrôles négatifs, tous rejetés). **[Calculé]** Ces tests soutiennent aussi, indépendamment, quatre des lapsus ($u_{98}$, $v_{94}$, le $a_3$ de la page 58, les dénominateurs de la page 53). Le mot « complet » n'a ici qu'un sens : chaque famille est placée. Il ne signifie pas que quoi que ce soit soit démontré.

Ce qui est venu ensuite en mathématiques (c'est **[Théorème]**, publié) :

- *Fonctions thêta factices.* Zwegers a montré, en 2002, qu'elles deviennent des formes modulaires analytiques réelles de poids $1/2$ une fois ajoutée une complétion non holomorphe ; Zagier (2009) leur a donné un nom, les *formes de Maass harmoniques* ; Bringmann et Ono ont utilisé la théorie pour des formules exactes.
- *Rang et crank.* Dyson demandait en 1944 une statistique qui expliquerait la congruence modulo 11 comme le rang explique celles modulo 5 et 7 ; Andrews et Garvan l'ont trouvée en 1988. Les tables des pages 58 à 61 concernent la série génératrice de cette statistique, écrites des décennies plus tôt. Ramanujan lui attachait-il un sens combinatoire ? Les pages ne le disent pas. **[Conjecture]**
- *Hardy–Ramanujan–Rademacher.* La série du carnet perdu pour les coefficients de $1/E_6$ est de la même famille que la formule exacte pour $p(n)$.

Ce que cela signifie pour la physique (énoncé à son vrai niveau ; c'est **[Physique]**, classe « mathématiques que les physiciens utilisent », non des découvertes sur la nature) :

- **Compter des états.** La formule de Cardy pour le nombre d'états d'une théorie conforme bidimensionnelle a, à charge centrale $c=1$, exactement l'exposant de la formule de Hardy–Ramanujan pour $p(n)$. En Lean, c'est de l'algèbre : `cardy_c1_eq_hardy_ramanujan`. **[Lean ✓]** C'est un énoncé sur un exposant, pas sur les trous noirs.
- **Trous noirs quantiques.** Dans certaines théories des cordes à supersymétrie $N=4$, les dégénérescences indexées des trous noirs quart-BPS sont des coefficients de Fourier de formes de Jacobi factices : c'est le résultat de Dabholkar, Murthy et Zagier (2012). **[Physique]** (dérivé dans la théorie des cordes, mathématiquement contrôlé). **Ce ne sont pas les séries de Ramanujan** : pour un indice premier, elles sont construites à partir des nombres de classes de Hurwitz–Kronecker. Les fonctions mêmes de Ramanujan apparaissent dans une famille voisine de poids 1, qui n'est pas le décompte des trous noirs : là, $\mathcal Q_{30}$ et $\mathcal Q_{42}$ sont dites « essentiellement égales » aux fonctions d'ordre 5 et d'ordre 7 de la lettre à Hardy. La correspondance avec nos lectures du registre n'a pas été calculée. **[Interprétation]**
- **Moonshine.** En 2010, Eguchi, Ooguri et Tachikawa ont observé que les coefficients du genre elliptique d'une surface K3 sont des dimensions de représentations du groupe de Mathieu $M_{24}$ ; Gannon a démontré que ce sont des caractères de véritables $M_{24}$-modules (prépublication arXiv, 2012). Cette fonction n'est pas sur les pages de Ramanujan. Dans l'extension *ombrale*, certaines de ses fonctions (ordre 3, ordre 10) sont *proposées* comme apparaissant pour d'autres éléments du groupe. **[Conjecture]** (la preuve d'existence ultérieure n'est pas dans notre bibliographie).
- **Hexagones durs.** Baxter a résolu en 1980 un gaz sur réseau avec les fonctions de Rogers–Ramanujan ; l'activité critique est $(11+5\sqrt5)/2$. **[Physique]** (solution exacte).

**Ce que nous ne disons pas.** Que Ramanujan ait anticipé quoi que ce soit en physique : les pages ne contiennent que des mathématiques ; il étudiait les $q$-séries pour elles-mêmes. Que les états des trous noirs astrophysiques aient été comptés : ils ne l'ont pas été. Que la théorie des cordes soit confirmée expérimentalement : elle ne l'est pas. Ni que les théorèmes Lean disent quoi que ce soit des hypothèses physiques qui donnent un sens à leurs équations : ils certifient de l'arithmétique et de l'algèbre.

### 5. Le registre de l'expédition

**Ce que nous avons trouvé.**

| | |
|---|---|
| Pages relues | 133 sur 133, et 8 pages de lettres |
| Lignes du registre | 1514 : 812 vérifiées jusqu'à $N$, 35 désaccords, 667 non vérifiées |
| Sur les 35 désaccords | 26 jugés lapsus de la page elle-même, 9 laissés ouverts |
| Second lecteur (1514 lignes) | 1413 d'accord, 68 corrigées, 23 ajoutées, 10 contestées |
| Par type d'énoncé ($q$-séries) | 497 vérifiées, 20 désaccords, 102 non vérifiées |
| Suites comparées à l'OEIS | 29 correspondances sur 76 recherches |
| Lean | crank jusqu'à $n=21$ ; les 200 cases de $u_n,v_n$ ; $1/E_6$ jusqu'à $n=12$ ; $79$ et $78$ ; 506 résidus ; Rogers–Ramanujan (séries formelles) |

**Ce que nous n'avons pas trouvé.**

- Un lecteur humain de nos transcriptions : aucun.
- Une identité du carnet perdu démontrée en Lean sous sa forme complète, telle qu'écrite sur sa page.
- La congruence $p(5n+4)\equiv0\pmod5$ de façon inconditionnelle en Lean ; les congruences modulo 7 et 11 pour tout $n$.
- Les tables des pages 65 à 68, 72, 73, 83, 84 et 86 : entiers avec multiplicités, griffonnages. Probablement du brouillon sur le crank, non testé.
- Une relation d'ordre sept dans les pages 1 à 88 : si la série inachevée de la page 19 allait vers les fonctions d'ordre sept de la lettre, comme la page 20 va vers l'ordre cinq, les pages ne le montrent pas.
- Une preuve que les 667 lignes non vérifiées sont justes ou fausses.
- Quoi que ce soit de nouveau. Un lapsus « dont nous ne savons pas qu'il ait été noté » signifie seulement que nous n'avons pas pu ouvrir les commentaires (la plupart des volumes d'Andrews et Berndt n'étaient pas accessibles).

> **Pour Alexis.** Dans une chasse au trésor, la liste « ce que nous n'avons pas trouvé » compte autant que la liste « ce que nous avons trouvé ». Elle dit aux prochains explorateurs où creuser. Peut-être seras-tu l'un d'eux.

### 6. Exercices pour l'explorateur

1. **(Page 58, à la main.)** Développe $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ jusqu'à $q^3$ et écris chaque coefficient dans les $a_k=x^k+x^{-k}$, avec $a_ia_j=a_{i+j}+a_{|i-j|}$. Vérifie qu'en $x=1$ tu trouves $p(1),p(2),p(3)=1,2,3$.
2. **(Les nombres barrés.)** Par ordinateur, calcule $\lambda_n$ pour $n\le 320$ et liste les $n$ tels que $\lambda_n\equiv-1\pmod{a_2}$ (prends $a_2=x^2+x^{-2}$ et réduis). Trouve celui qui manque à la page 61 entre 190 et 222.
3. **(Deux cases.)** Calcule $u_{98}$ avec un programme et tranche entre $-58$ et $-59$. Pourquoi ne peux-tu pas « corriger » la page en choisissant la lecture qui convient ?
4. **(Puissances quatrièmes.)** Démontre $\mu^4+\nu^4+(\mu+\nu)^4=2(\mu^2+\mu\nu+\nu^2)^2$ en développant. Puis montre *à la main* que 79 demande au moins 19 puissances quatrièmes : pourquoi seuls $0,1,2$ peuvent apparaître, et combien de quatre faut-il ?
5. **(Les tables de résidus.)** Reconstruis les premières lignes de la table des pages 87–89 avec la récurrence pentagonale $p(n)=p(n-1)+p(n-2)-p(n-5)-\cdots$ (Exercice G.5.3), et vérifie les colonnes nulles en $5k+4$, $7k+5$, $11k+6$.
6. **(Deux visages du même symbole.)** Aux pages 9, 13, 18, 20 et 130, la lettre $\phi$ désigne des fonctions différentes. Écris pour chaque page les quatre premiers termes de la série nommée $\phi$, et montre que deux quelconques d'entre elles sont différentes.
7. **(Une loi de croissance.)** Pour $f(q)$ de la dernière lettre, calcule les 50 premiers coefficients et compare $|a_n|$ à $\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}$. Quelle est l'erreur relative en $n=50$ ?
8. **(Pour les braves, ouvert.)** La page 19 s'arrête au milieu d'une série $F(q^{1/7})$. Peux-tu l'achever ? Mène-t-elle aux fonctions d'ordre sept ? C'est une question sur le manuscrit, non un théorème connu. **[Conjecture]**

> **Pour Alexis.** Une carte n'est pas faite pour être admirée. Elle est faite pour qu'on marche dessus. Prends l'exercice qui te paraît le plus facile et fais-le au crayon. Si tu y trouves une erreur, c'est ainsi que commencent les vraies chasses au trésor.

*Les sources de chaque énoncé factuel de cet interlude sont listées dans `parts/hunt_checks.md`.*

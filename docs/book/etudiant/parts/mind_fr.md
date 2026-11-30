<!--
Fragment : intermède sur le cerveau (français). À insérer entre deux chapitres par l'assembleur.
Sources et ce que chacune montre ou ne montre pas : parts/mind_sources.md.
Figures : figures/f30_brain_budget.svg, f31_number_sense.svg, f32_insight_timeline.svg, f33_expertise_chunks.svg
(générées par parts/make_figures3.py). Statut de ce texte : une lecture de la littérature publiée
et une hypothèse étiquetée. Ce n'est pas un résultat et cela n'explique pas Ramanujan.
-->

## Intermède — Comment un cerveau humain peut-il voir de telles formules ?

> *Avant de creuser, le chasseur de trésors pose une autre question que le mathématicien. Le mathématicien demande : « La formule est-elle vraie ? » Le chasseur demande : « Qui a dessiné cette carte, et comment savait-il où regarder ? »*

Tout au long de ce livre, nous avons suivi une piste de formules laissées par Ramanujan : sur une ardoise, dans des carnets, dans des lettres, sur les feuilles volantes que nous avons appelées le Carnet perdu. Nous les avons vérifiées, en Lean quand nous le pouvions, en nombres exacts quand nous ne le pouvions pas ; nous avons vu que la plupart sont vraies, quelques-unes fausses, et que quelques-unes sont encore des coffres fermés. Une dernière question demeure, celle que pose d'abord un enfant : *comment savait-il où creuser ?*

Cet intermède n'y répond pas. Personne ne le peut. Il rassemble ce que les sciences du cerveau et de l'esprit disent réellement de l'intuition mathématique en général, dit sans détour ce qui est solide et ce qui est conjecture, puis dessine une carte, clairement étiquetée comme hypothèse, de la façon dont une proposition à la Ramanujan pourrait naître. Une carte n'est pas le territoire. Chaque énoncé porte une étiquette.

### Les étiquettes de cet intermède

| Étiquette | Sens |
|---|---|
| **[Établi]** | Rapporté par une étude évaluée par les pairs ou par une mesure standard, et vérifié dans la source publiée pour ce livre. Vrai pour les personnes étudiées, en moyenne, dans les conditions de l'étude. |
| **[Plausible]** | Compatible avec plusieurs études, mais contesté, indirect, ou fondé sur de petits échantillons. Raisonnable à croire, imprudent d'en dépendre. |
| **[Spéculation]** | Une supposition qui s'accorde avec les faits et que personne n'a testée. Elle est là parce qu'une chasse au trésor a besoin d'hypothèses, jamais parce qu'elle serait connue. |
| **[Interprétation]** | La synthèse personnelle de l'auteur, mise en récit. C'est une hypothèse, pas un résultat ; nous disons ce qui pourrait la tester. |

Ces étiquettes s'ajoutent à celles du livre ([Lean ✓], [Théorème], [Physique], [Conjecture], [Faux], [Calculé]). Trois règles valent pour tout l'intermède. Premièrement, **aucune étude de neurosciences n'a jamais examiné le cerveau de Ramanujan**, et aucune ne le peut : il est mort en 1920. Deuxièmement, nous ne posons **aucun diagnostic médical ou psychologique sur personne, vivant ou mort**. Troisièmement, les lectures des manuscrits qui fondent les chapitres précédents ont été faites par des agents d'IA, et un accord numérique fini est un indice, pas une preuve.

---

### 1. L'indice du premier coffre : ce que Ramanujan a dit de lui-même

Commençons là où commence le chasseur, par les témoignages, en prenant garde à celui qui parle.

**Ce qui est documenté.** Ramanujan est né en 1887 dans le sud de l'Inde. Vers quinze ans, il emprunta à la bibliothèque d'un collège un gros recueil de G. S. Carr, le *Synopsis of Elementary Results in Pure and Applied Mathematics*, publié en 1886. Bruce Berndt, qui a passé des décennies à éditer les carnets, le décrit comme un livre de formules aux démonstrations très brèves et sommaires, environ 4 865 formules au total, et note qu'il ne contient rien sur les fonctions d'une variable complexe ni sur les fonctions elliptiques. Les travaux ultérieurs de Ramanujan sur les fonctions elliptiques et modulaires sont pourtant profonds. [Établi, d'après la préface de Berndt aux *Ramanujan's Notebooks, Part I* et les biographies usuelles.] Relisons cela en chasseur de trésors : sa première carte était une *liste de résultats*, non un cours de démonstrations. Il a appris les mathématiques comme on apprend une côte : en la longeant à pied.

**Ce que lui et d'autres ont rapporté.** La tradition biographique, dont *The Man Who Knew Infinity* (1991) de Robert Kanigel est la source moderne principale, rapporte que Ramanujan attribuait ses intuitions à sa déesse familiale Namagiri ; que sa mère avait rêvé de la déesse ; et qu'il a décrit un rêve où une main écrivait des intégrales elliptiques sur un écran rouge, qu'il notait au réveil. Le papier coûtant cher, on pense qu'il travaillait beaucoup sur une ardoise et ne recopiait que les résultats dans ses carnets. Berndt pensait que Ramanujan pouvait démontrer la plupart de ses résultats mais n'en consignait pas les preuves. [Établi : il a tenu de tels propos et les biographes les rapportent ; que Ramanujan pût prouver la plupart de ses résultats est un jugement de Berndt, non une mesure.] Nous lisons ces récits par des sources secondaires, sans avoir le texte de Kanigel sous les yeux pour la formulation exacte ; nous n'en citons donc aucune phrase.

**Ce que Hardy a rapporté.** G. H. Hardy, qui l'a fait venir à Cambridge en 1914, a écrit à propos de la première lettre que les formules « m'ont complètement vaincu ; je n'avais jamais rien vu qui leur ressemble le moins du monde », et qu'elles « doivent être vraies, car, si elles ne l'étaient pas, personne n'aurait l'imagination de les inventer » (tel que cité par Kanigel ; traduction de l'anglais par nous). Sur sa formation, Hardy a écrit : « Les limites de son savoir étaient aussi stupéfiantes que sa profondeur. » Et Hardy était clair : l'intuition n'est pas l'infaillibilité. En théorie analytique des nombres, disait-il, une grande partie de ce que Ramanujan imaginait était faux. [Établi comme jugements rapportés de Hardy ; le livre de Hardy *Ramanujan: Twelve Lectures* (1940) discute longuement les endroits où Ramanujan s'est égaré.]

**Ce que cela montre et ne montre pas.** Le récit qu'un homme fait de l'origine d'une idée renseigne sur *ce qu'il a ressenti*, filtré par sa culture et sa foi. La dévotion de Ramanujan était sincère ; il disait, rapporte-t-on, qu'une équation n'avait pour lui aucun sens si elle n'exprimait pas une pensée de Dieu. C'est un indice sur l'*expérience* de la découverte, et des humains de bien des domaines décrivent des résultats qui arrivent tout faits, sans prévenir, « de nulle part ». Mais l'introspection est un mauvais instrument pour trouver des causes. Nous ne concluons ni que la déesse a écrit les formules, ni qu'elle ne l'a pas fait ; nous notons seulement que la science ne peut pas toucher à cette question. [Établi comme témoignage ; toute lecture causale sort de la science.]

Mettons donc le témoignage de côté et posons une question plus petite, à laquelle on peut répondre : que sait la science de la façon dont *n'importe quel* cerveau humain parvient à voir un motif mathématique ?

---

### 2. Le terrain : ce qu'est le cerveau et ce qu'il coûte

La figure 30 donne les dimensions du cartographe.

![Le budget du cerveau](figures/f30_brain_budget.svg)

**Il est petit et coûteux.** Chez l'adulte moyen, le cerveau représente environ 2 % du poids du corps mais consomme environ 20 % de l'oxygène et des calories du corps, un taux remarquablement constant quelle que soit l'activité (Raichle et Gusnard, 2002, *PNAS*). [Établi.] Si un corps au repos dépense environ 100 watts, cela fait environ 20 watts, la puissance d'une petite ampoule ; ce dernier pas est notre propre arithmétique, pas une mesure que nous citons. [Calculé, informel.] Le nombre importe moins que la morale : un cerveau ne peut pas se permettre de stocker le monde. Il doit le *comprimer*.

**Il a beaucoup de pièces.** Azevedo et ses collègues (2009, *Journal of Comparative Neurology*) ont compté directement les cellules de cerveaux d'hommes adultes, par une méthode appelée fractionneur isotrope, et trouvé en moyenne environ 86 milliards de neurones et environ 85 milliards de cellules non neuronales. L'ancien chiffre des manuels, 100 milliards de neurones et dix fois plus de cellules gliales, n'avait jamais été compté directement. Environ 19 % des neurones sont dans le cortex cérébral, qui représente environ 82 % de la masse du cerveau. [Établi ; l'échantillon était petit, et la conclusion de l'étude elle-même est que le cerveau humain ressemble à un cerveau de primate agrandi, non à quelque chose d'exceptionnel dans sa composition.] Il n'y a donc pas de nombre magique de cellules à chercher.

**Ce que cela nous apprend.** Rien sur Ramanujan, qui pouvait avoir, pour autant que nous le sachions, n'importe quel cerveau dans l'éventail humain ordinaire. Cela donne l'échelle du problème : des dizaines de milliards de neurones, avec le budget d'une ampoule, produisent des mathématiques. Quoi qu'elle soit, l'intuition est faite de composants bon marché, lents et bruités, que le temps et l'exercice ont appris à deviner très bien.

---

### 3. La première clé : un sens du nombre avec lequel nous naissons tous

Ici la science devient solide.

**Les bébés et le nombre.** Montrez à un nourrisson de six mois une suite de tableaux de 8 points, puis un nouveau tableau. S'il compte 16 points, le bébé le remarque ; s'il en compte 12, non (Xu et Spelke, 2000, *Cognition*, avec taille et densité contrôlées). [Établi.] Le nourrisson ne compte pas ; il perçoit la quantité *approximativement*, et sa sensibilité dépend du **rapport** des deux quantités : 1:2 oui, 2:3 non.

**La loi de Weber.** La même loi de rapport gouverne les adultes. Les psychologues appellent cela le *système numérique approximatif* (SNA) et décrivent sa finesse par une *fraction de Weber* $w$ : plus $w$ est petite, plus la discrimination est fine. Dans un modèle où la représentation interne de chaque quantité est une courbe en cloche bruitée, la probabilité de répondre juste en comparant $n$ et $r\,n$ objets est

$$P = 1 - \tfrac12\,\mathrm{erfc}\!\left(\frac{r-1}{\sqrt{2}\,w\,\sqrt{1+r^2}}\right).$$

Halberda et Feigenson (2008, *Developmental Psychology*) ont estimé $w$ selon l'âge par l'ajustement de ce modèle : environ 0,525 à trois ans, 0,383 à quatre, 0,229 à cinq, 0,179 à six, et 0,108 chez l'adulte. [Établi pour ces échantillons et ce modèle ; l'article note lui-même que la dispersion individuelle à chaque âge restait à déterminer.] La figure 31 trace les courbes qui en résultent ; nous les avons calculées pour ce livre à partir de ces nombres. [Calculé.]

![Le sens du nombre suit une loi de rapport](figures/f31_number_sense.svg)

Deux faits de plus. La précision continue de s'améliorer à l'âge adulte et culmine vers 30 ans dans un échantillon de plus de 10 000 personnes testées en ligne, puis décline (Halberda et al., 2012, *PNAS*). Et les différences entre individus sont grandes à tout âge. [Établi.]

**Cela compte-t-il pour les mathématiques ?** Dans une étude célèbre, Halberda, Mazzocco et Feigenson (2008, *Nature*) ont trouvé que la finesse du sens du nombre d'adolescents de 14 ans était corrélée à leurs notes de mathématiques des années précédentes. [Établi comme corrélation.] Prudence : des travaux ultérieurs ont mis en doute la force et la généralité de ce lien (une étude de Inglis et collègues, 2011, l'a trouvé chez les enfants mais pas chez les adultes), et une corrélation ne dit pas que le sens du nombre *cause* le talent mathématique. [Plausible que les deux soient liés ; le sens de la causalité est ouvert.]

**Où il habite.** La neuroscience du nombre désigne une région autour du **sillon intrapariétal**, un pli du lobe pariétal, au-dessus et en arrière de l'oreille. Dehaene, Piazza, Pinel et Cohen (2003, *Cognitive Neuropsychology*) proposent trois circuits pariétaux pour le nombre : un système intrapariétal bilatéral pour la quantité, un système du gyrus angulaire gauche lié au nombre verbal, et un système pariétal supérieur postérieur pour l'attention. Ils soutiennent que le segment horizontal du sillon intrapariétal est le meilleur candidat à une région numérique spécifique d'un domaine, car il répond dès que l'on manipule des nombres, quelle que soit la notation. [Établi comme synthèse de données d'imagerie et de lésions ; le modèle des « trois circuits » est une théorie, [Plausible].]

**Et la surprise des experts.** Si les mathématiques avancées reposaient sur le langage, on s'attendrait à les trouver dans les régions du langage. Amalric et Dehaene (2016, *PNAS*) ont examiné par imagerie des mathématiciens professionnels et des témoins non mathématiciens de niveau académique comparable pendant qu'ils jugeaient la vérité d'énoncés d'analyse, d'algèbre, de topologie et de géométrie. Chez les mathématiciens, les régions mobilisées se situaient en dehors des aires classiques du langage et recoupaient les circuits qui répondent aux nombres et à l'espace chez tout le monde ; les auteurs concluent que l'expertise mathématique de haut niveau et le sens élémentaire du nombre partagent des racines communes dans un circuit non linguistique. [Établi comme résultat de cette étude.] La réserve honnête, que les auteurs discutent eux-mêmes : les mêmes régions frontopariétales servent à beaucoup d'autres choses, comme l'attention, la mémoire de travail et l'effort ; l'étude ne prouve donc pas que le sens du nombre *produit* les mathématiques avancées. [Plausible comme interprétation.]

Pour le chasseur, voici la première vraie clé : le sens qui permet à un bébé de distinguer un tas de huit d'un tas de seize et celui qui permet à un mathématicien de juger une formule sont, de façon mesurable, voisins. Pour le cerveau, une formule n'est peut-être pas une phrase. C'est peut-être une *forme* dont on sent qu'elle est équilibrée ou bancale.

---

### 4. La deuxième clé : l'expertise est une bibliothèque de blocs

Un maître d'échecs à qui l'on montre quelques secondes une position de vraie partie peut replacer la plupart des pièces ; un novice en replace un tiers. Les chiffres classiques, de Chase et Simon (1973) tels que résumés par Simon et Chase dans *American Scientist*, sont environ 93 % contre environ 33 % pour une position d'environ 25 pièces. Sur des échiquiers où les pièces sont placées au hasard, tout le monde, maître comme novice, ne retient que trois ou quatre pièces. [Établi pour l'étude classique, qui portait sur très peu de joueurs ; des travaux ultérieurs (Gobet et Simon, 1996) ont trouvé que les bons joueurs gardent un certain avantage même sur les positions au hasard : l'effet est réel mais moins net que décrit d'abord. Les chiffres ci-dessus viennent du résumé secondaire, pas de l'article original.] L'explication, la théorie des *blocs* (« chunking »), est que les experts ne retiennent pas plus de choses mais de plus grandes choses : des motifs familiers, estimés à des dizaines de milliers, reconnus d'un coup d'œil. [Plausible ; le célèbre nombre de 50 000 blocs est une estimation, non un décompte.]

![L'expertise comme blocs, et les limites de la pratique](figures/f33_expertise_chunks.svg)

L'expertise, est-ce seulement de la pratique ? Le panneau de droite de la figure 33 apporte une réponse qui dégrise. Macnamara, Hambrick et Oswald (2014, *Psychological Science*) ont rassemblé de nombreuses études et trouvé que la quantité de *pratique délibérée* expliquait environ 12 % de la variation des performances au total : 26 % dans les jeux, 21 % en musique, 18 % en sport, mais environ 4 % en éducation et moins de 1 % dans les professions. La pratique est importante, concluent les auteurs, mais pas autant qu'on l'a soutenu ; l'âge de début, la mémoire de travail et d'autres facteurs comptent aussi. [Établi comme méta-analyse ; les tailles d'effet sont débattues, par exemple dans des réanalyses des études sur la musique.]

Ce qu'on peut en tirer est modeste. [Plausible] : un mathématicien qui a examiné des milliers de séries, de produits et de fractions a une grande bibliothèque de formes reconnaissables, et voit « la même chose encore » là où un novice voit un fourré de symboles. [Établi] : les experts des jeux se rappellent mieux les vraies positions. [Spéculation] : la bibliothèque de Ramanujan était exceptionnellement grande ou bien rangée ; nous ne le savons pas, et le talent n'est pas qu'une affaire d'heures.

---

### 5. La troisième clé : dormir dessus, et l'esprit qui vagabonde

Les mathématiciens racontent depuis toujours la solution qui arrive après une promenade ou au réveil. Le laboratoire en a étudié une version apprivoisée.

**Sommeil et intuition soudaine.** Dans l'article de *Nature* « Sleep inspires insight » (Wagner, Gais, Haider, Verleger et Born, 2004), des volontaires s'entraînaient à une tâche de suites de nombres qui cachait une règle de raccourci. Après huit heures de sommeil ou d'éveil, ils étaient retestés. Dans le groupe qui avait dormi, 13 sur 22 (59,1 %) ont découvert la règle cachée ; dans un groupe resté éveillé, seulement 5 sur 22 (22,7 %). Le sommeil n'apportait aucun avantage sans entraînement initial, et un ralentissement des temps de réaction au cours du sommeil précédait la découverte. [Établi comme résultat d'une étude à petits groupes ; il faut les réplications que la littérature a en partie données et en partie mises en doute, ce que nous n'avons pas passé en revue.]

**Le sommeil paradoxal.** Cai, Mednick, Harrison, Kanady et Mednick (2009, *PNAS*) ont utilisé des siestes et un test d'associations de mots éloignés. Une sieste contenant du sommeil paradoxal (REM) a amélioré de près de 40 % par rapport au matin la performance sur les problèmes dont les éléments avaient été amorcés plus tôt ; le repos calme et le sommeil non-REM, non. Les auteurs suggèrent que le REM aide à intégrer des informations non associées. [Établi pour cette expérience ; l'échantillon était petit et le mécanisme est une hypothèse, [Spéculation].]

![Dormir dessus](figures/f32_insight_timeline.svg)

**L'esprit qui vagabonde.** En 2001, Raichle et ses collègues ont décrit un « mode par défaut » du fonctionnement cérébral : un ensemble de régions plus actives au repos que pendant des tâches externes exigeantes. Christoff et ses collègues (2016, *Nature Reviews Neuroscience*) ont construit un cadre qui traite la divagation de l'esprit comme un membre d'une famille de pensées spontanées, qui comprend aussi le rêve et la pensée créative : des pensées qui surgissent quand les contraintes automatiques et délibérées sont faibles. [Établi que ces réseaux existent et sont étudiés ; [Plausible] que la pensée spontanée contribue aux sauts créatifs ; le rôle exact du réseau par défaut dans la créativité n'est pas tranché.]

Ce sont des tâches de laboratoire faites avec des étudiants ; aucune n'est de la recherche mathématique. Elles soutiennent seulement ceci : le cerveau continue de travailler sur un problème quand nous n'y travaillons pas, et le sommeil peut l'aider à trouver une structure cachée. Si Ramanujan s'est réveillé avec une formule, c'est un *genre* de chose que les cerveaux sont connus pour faire. Cela ne dit pas *à quelle fréquence, avec quelle réussite, ni par quel mécanisme* chez lui. [Plausible.]

---

### 6. Une théorie à tenir d'une main légère : le cerveau comme machine à deviner

Une vaste famille de théories, présentée dans une synthèse très lue par Andy Clark (2013, *Behavioral and Brain Sciences*), dit que le cerveau est une machine à prédire : il construit une hiérarchie de modèles qui prédisent les signaux entrants, et apprend en minimisant l'*erreur de prédiction*. Dans cette vision, l'« intuition » est ce que ressent, de l'intérieur, un modèle prédictif bien entraîné : une prédiction qui arrive avant la preuve, parce que le modèle est déjà façonné par des milliers de cas antérieurs. [Plausible comme théorie, avec un débat ouvert sur ce qu'elle explique et sur sa réfutabilité. Ce n'est **pas** un fait établi sur les mathématiciens.]

Pourquoi est-elle tentante pour notre récit ? Parce qu'elle explique quelque chose que nous connaissons tous : une bonne intuition vient *d'abord* et *vite*, et l'étape lente et coûteuse est la vérification. Le pipeline de ce livre, de la lettre au noyau de Lean, a exactement cette forme : intuition, puis essai numérique, puis énoncé, puis preuve.

---

### 7. Les prodiges : un mot de prudence

Certaines personnes calculent de façon stupéfiante, ou nomment le jour de la semaine de n'importe quelle date, ou dessinent une ville de mémoire. L'aperçu de Darold Treffert (2009, *Philosophical Transactions of the Royal Society B*) décrit le syndrome savant comme rare, souvent lié à des conditions du spectre de l'autisme ou à d'autres conditions développementales ou acquises, et les talents prodigieux comme étroitement liés à la mémoire (un point que nous n'avons vu que par une citation secondaire). Allan Snyder et John Mitchell (1999, *Proceedings of the Royal Society B*) ont proposé que la machinerie du calcul entier ultrarapide pourrait être présente en chacun, sans être facilement accessible. [Établi comme synthèses publiées et hypothèse publiée ; la proposition de Snyder et Mitchell est [Spéculation] ; d'autres chercheurs attribuent les talents calendaires et de calcul surtout à une pratique intense et à un intérêt particulier.]

Nous nous arrêtons là, volontairement. Ramanujan est parfois comparé à ces cas dans la presse populaire. Rien ne le place dans une catégorie clinique, et nous ne proposons **aucun diagnostic, posthume ou autre**. Ses capacités documentées incluent ce que les savants ne montrent d'ordinaire pas : des mathématiques nouvelles, profondes, originales, avec des résultats que la génération de Hardy a mis des décennies à apprécier. La comparaison explique peu et risque beaucoup.

---

### 8. La carte : comment une proposition à la Ramanujan pourrait-elle naître ? [Interprétation]

Dessinons maintenant la carte. Tout ce qui suit est la *synthèse* de l'auteur, une hypothèse assemblée avec les pièces ci-dessus et le dossier biographique. C'est [Interprétation] de bout en bout. Chaque étape repose sur des éléments documentés, étiquetés séparément ; c'est l'*assemblage* qui n'est pas documenté.

**Étape 1. Une vaste exposition à des exemples.** Il est parti du *Synopsis* de Carr, un catalogue de résultats [Établi], et les biographes le décrivent calculant prodigieusement (nous n'avons pas vérifié les passages) [Plausible]. Côté cognition, on apprend des motifs à partir d'exemples ; les blocs demandent des milliers de cas. [Plausible.]

**Étape 2. Compression en motifs.** Un cerveau qui a rencontré beaucoup de partitions, de fractions continues et de séries en $q$ peut les comprimer en quelques formes reconnaissables. C'est l'histoire des blocs de la section 4, appliquée aux formules. [Spéculation appliquée à lui.]

**Étape 3. Analogie.** Une forme vue dans un domaine, disons une fraction continue, est essayée dans un autre, disons une série en $q$. Les identités de Rogers–Ramanujan, les fonctions thêta simulées (mock theta) et les congruences de partitions vivent toutes à de tels points de rencontre. [Plausible comme mécanisme général de la découverte mathématique ; Spéculation sur sa pensée.]

**Étape 4. Vérification numérique à la main.** Un candidat est testé sur de nombreux chiffres. S'il concorde, la confiance monte ; sinon, on l'abandonne ou on le répare. L'habileté de calcul qu'on lui prête rend cette étape crédible pour lui. [Plausible.] C'est exactement l'étape que notre dépôt mécanise, en arithmétique exacte, avant tout énoncé Lean.

**Étape 5. Conjecture.** Le motif est consigné sous forme de formule. [Établi : les carnets et les lettres contiennent des formules sans preuve ou presque.]

**Étape 6. Le pas manquant : la preuve.** Ici, d'après Hardy et d'après le dossier moderne, la chaîne se casse de façon intéressante. Parfois la formule est juste (les identités de Rogers–Ramanujan, que nous avons démontrées en Lean dans un chapitre précédent), parfois elle est fausse (les points que nous marquons [Faux]), parfois elle est juste pour des raisons qu'il n'a pas données. L'intuition produit des *candidats* ; seule la preuve transforme des candidats en théorèmes. [Établi comme caractéristique du dossier.]

**Où l'hypothèse pourrait échouer.** Il se peut que le processus de Ramanujan n'ait pas eu ces étapes ; les étapes 1 à 5 pourraient être une rationalisation après coup, comme le sont si souvent les récits introspectifs. Il se peut que son imagerie mentale ou son sens de la « beauté » ait fait l'essentiel du travail, ce qui n'est pas dans le modèle. Il se peut que des facteurs génétiques ou développementaux rares aient joué un rôle qu'aucun modèle de cerveaux moyens ne capte. Nous ne savons pas.

**Quelles expériences pourraient tester des morceaux.** Attention : aucune ne teste l'histoire de *Ramanujan*. Elles testent si *les morceaux sont justes pour des humains vivants et pour des machines*.

1. *Jugements de plausibilité par des mathématiciens experts.* Montrer à des mathématiciens des identités vraies et fausses de forme semblable, en expositions brèves chronométrées, et mesurer si la justesse dépasse le hasard, comment elle dépend de l'expérience, et si elle est corrélée à la rapidité de la première impression. Si le jugement rapide des experts bat le hasard sur des identités nouvelles, l'« intuition comme connaissance de motifs comprimée » gagne du soutien ; sinon, elle en perd. [Spéculation comme proposition ; à notre connaissance non faite sous cette forme exacte, et nous n'avons pas cherché de façon exhaustive.]
2. *Imagerie pendant des jugements de formules*, prolongeant Amalric et Dehaene (2016) : les régions du nombre et de l'espace répondent-elles *davantage* aux formules vraies qu'à des formules fausses semblables ? [Spéculation.]
3. *Les machines comme modèles de la fabrication de conjectures.* Deux études publiées montrent que des machines peuvent engendrer des conjectures que des mathématiciens examinent ensuite. Davies et ses collègues (2021, *Nature*) ont utilisé l'apprentissage automatique pour trouver des motifs entre objets mathématiques et des techniques d'attribution pour suggérer des conjectures en théorie des nœuds et en théorie des représentations ; des critiques comme Ernest Davis ont soutenu que l'expression « guider l'intuition » exagère ce qu'a fait le réseau. [Établi comme travail publié ; sa portée est débattue.] Raayoni et ses collègues (2021, *Nature*) ont construit la « Ramanujan Machine », des algorithmes qui cherchent des formules pour des constantes fondamentales, en particulier des fractions continues, et rapporté des dizaines de formules connues et de nouvelles conjectures, dont certaines ont été prouvées depuis et d'autres restent ouvertes. [Établi comme travail publié.] Cela ne montre pas comment Ramanujan faisait. Cela montre que des *parties* de la boucle (chercher des motifs, vérifier numériquement, énoncer une conjecture) peuvent être faites par des algorithmes, ce que prédirait une hypothèse comme la nôtre si la boucle relève largement de la recherche et de la compression. [Plausible.]
4. *Lean comme juge.* Dans ce dépôt, des énoncés de formules de Ramanujan sont testés sur de nombreux chiffres puis formalisés en Lean 4. Ce pipeline ne dit pas comment Ramanujan a trouvé ses formules, mais il mesure quelle fraction de ses intuitions survit : une *grandeur sur son intuition* que les carnets permettent d'étudier, avec la réserve que les manuscrits ont été lus par des agents d'IA et qu'un accord fini est un indice, pas une preuve. [Calculé et Lean ✓ dans les chapitres concernés.]

---

### 9. Ce que nous ne pouvons pas savoir

Une chasse au trésor ne vaut que si la carte est honnête sur ses blancs. Nous ne pouvons pas savoir :

- **Comment était son cerveau.** Il n'existe aucune image et aucun moyen d'en obtenir. [Inconnaissable.]
- **S'il était un cas atypique ordinaire ou inhabituel.** Le génie est une étiquette, pas une mesure.
- **Quelle part de ses résultats est venue par les rêves, par le calcul ou par la pensée lente.** Il ne reste que ses propres récits.
- **Si l'on peut mettre une cause sur le sentiment qu'une formule « doit être vraie ».** La remarque de Hardy sur l'imagination est un témoignage d'émerveillement, non une théorie.
- **Si un diagnostic apporterait quoi que ce soit.** Non, et ce n'est pas à nous de le faire.

Ce que nous *pouvons* dire est plus petit et, nous semble-t-il, beau : les dons de Ramanujan étaient des dons *humains*. Les ingrédients que la science sait nommer (un sens du nombre, une bibliothèque de motifs, un appétit d'exemples, le sommeil, la pensée spontanée) sont partagés par tous les cerveaux. Ce qui est exceptionnel, c'est leur *combinaison et leur intensité*, chez une personne à qui l'on a donné un livre de formules, une ardoise, et une raison de continuer.

---

### 10. Coffres encore fermés : ce qu'il reste à trouver

Chacune de ces pistes est une proposition de recherche, non un résultat.

- **Étudier ce que ressentent les experts quand une formule « a l'air juste ».** Des expériences soignées sur la vitesse et la justesse des premières impressions de mathématiciens devant des identités, en contrôlant la difficulté de la notation. [Spéculation, testable.]
- **Comparer carnets et recherches automatiques.** Combien des formules des carnets une recherche de type Ramanujan Machine aurait-elle pu trouver, et lesquelles sont hors de sa portée ? [Spéculation, testable avec des formules publiées.]
- **Compression et preuve.** Les formules que Ramanujan a trouvées *sans* preuve ont-elles des preuves formelles anormalement courtes ? Un corpus d'énoncés Lean, comme celui que construit ce livre, pourrait répondre, sous réserve que la longueur d'une preuve Lean dépend de la bibliothèque. [Spéculation, testable.]
- **Enseigner tôt la chasse aux motifs.** Puisque le sens du nombre est présent dès la petite enfance et s'améliore pendant des décennies, et puisque les jeux et la musique montrent de plus grands effets de la pratique que les professions, on peut tester si une activité numérique *ludique* améliore la finesse du sens du nombre approximatif et, plus tard, l'aisance symbolique. Des essais existent et leurs résultats sont mitigés ; nous ne les avons pas passés en revue, donc nous n'affirmons rien. [Spéculation comme piste de recherche.]

---

> **Pour Alexis.** Voici un secret sur lequel les scientifiques s'accordent : tu es né avec un sens du nombre. À six mois, tu savais déjà distinguer un tas de huit d'un tas de seize sans compter. Ton cerveau est bon, dès maintenant, pour trois choses dont les mathématiciens ont besoin.
>
> **La curiosité.** Ton cerveau adore les surprises : il est fait pour remarquer quand le monde fait quelque chose qu'il n'attendait pas. Le métier de mathématicien, c'est de sentir ce petit choc (« attends, pourquoi ceci est-il égal à cela ? ») et de ne pas détourner les yeux.
>
> **Le jeu.** La meilleure façon de se faire une bibliothèque de motifs, c'est de jouer avec des exemples : dessine les partitions de 6 sur une feuille, essaie le même jeu avec 7, avec 8, et regarde les formes se répéter. Personne n'a demandé à Ramanujan d'aimer les nombres ; il a emprunté un livre et n'a plus pu s'arrêter.
>
> **La chasse aux motifs.** Cherche ce qui reste pareil quand le reste change. Puis fais comme Hardy : demande-toi « est-ce *toujours* vrai ? » et « comment convaincrais-je un ami très têtu ? ». Dans ce livre, l'ami têtu est un ordinateur ; l'ami têtu peut aussi être toi.
>
> Dormir aide. Pas parce que le sommeil serait magique, mais parce qu'un cerveau fatigué ne sait plus comparer ni comprimer. Et souviens-toi que la pratique n'est *pas* tout : tu as le droit d'être différent, comme le dit la dédicace de ce livre. Chasse le trésor à ta manière. La carte sera la tienne.
>
> Une dernière chose, honnête : personne ne sait comment Ramanujan faisait. Quand l'indice manque sur la carte, la chasse n'est pas finie. Elle est à toi.

---

### Résumé de l'intermède

| Question | Réponse en une ligne | Étiquette |
|---|---|---|
| Existe-t-il un sens cérébral du nombre ? | Oui : bébés et adultes comparent les quantités par leur rapport ; la finesse change avec l'âge. | [Établi] |
| Les mathématiques avancées utilisent-elles les régions du langage ? | Dans une étude de 2016 sur des mathématiciens professionnels, surtout non ; elles recrutent les circuits du nombre et de l'espace. | [Établi] |
| Les experts voient-ils de plus grands motifs ? | Aux échecs, oui (blocs) ; les chiffres exacts et le rôle de la pratique sont débattus. | [Établi] / [Plausible] |
| Le sommeil aide-t-il l'intuition soudaine ? | Dans deux études de laboratoire, oui, sur de petits échantillons. | [Établi] / [Plausible] |
| L'intuition est-elle un modèle prédictif ? | Une théorie de premier plan ; non prouvée pour les mathématiques. | [Plausible] |
| Comment Ramanujan faisait-il ? | On l'ignore. La carte en six étapes est une hypothèse. | [Interprétation] / [Spéculation] |
| Était-il un « savant » ou avait-il une condition ? | Aucune preuve ; nous ne posons aucun diagnostic. | — |

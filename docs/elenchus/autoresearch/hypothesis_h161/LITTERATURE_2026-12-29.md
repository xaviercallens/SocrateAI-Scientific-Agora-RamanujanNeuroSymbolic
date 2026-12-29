# H161 : recherche bibliographique du 2026-12-29

Question : la 3-dissection de R(q) = (q,q^4;q^5)∞/(q^2,q^3;q^5)∞ et de 1/R(q) (H161) est-elle déjà publiée ?

Réponse à ce jour : **aucune publication trouvée** dans ce qui a pu être lu. Ce n'est pas une preuve
d'absence : les chapitres des livres n'ont pas été lus en entier, et zbMATH n'a pas pu être interrogé.
Recherche faite par un agent IA ; non relue par un humain.

## Ce qui est publié sur les dissections de R(q)

| Modulus | Fonction | Source |
|---|---|---|
| 5 | R(q), 1/R(q) | Ramanujan (Lost Notebook) ; Andrews, Adv. Math. 41 (1981) ; Hirschhorn, Ramanujan J. 2 (1998) 521–527 |
| 2, 4 | R(q), 1/R(q) | conjectures de Hirschhorn ; Lewis–Liu, Ramanujan J. (2000) ; Hirschhorn, Ramanujan J. 24 (2011) 85–92 ; Yao–Xia, Ramanujan J. 30 (2013) |
| 2, 4 | G(q), H(q) | Hirschhorn, Ramanujan J. 40 (2016) 227–235 |
| 5 | k = qR(q)R(q²)², κ et inverses | Chern–Tang, Czech. Math. J. 71 (2021) (arXiv 2003.12706) |
| 5 (et autres, via récurrences) | familles P, Q, G(m,n,p) | Chern–Tang, Bull. Aust. Math. Soc. 103 (2021) ; Paudel–Sellers–Wang, arXiv 2609.13131 |
| 2, 3, 4, 6 | fraction continue **cubique** (q,q^5;q^6)/(q^3,q^3;q^6) | Hirschhorn–Roselin (2010) : autre fonction |

## Sources consultées et ce qu'elles disent

- **Hirschhorn, *The Power of q* (Springer 2017), table des matières complète (44 chapitres).**
  - Les chapitres sur R(q) sont 15, 16 (développement en série, c'est-à-dire la 5-dissection) et 17,
    intitulé « The 2- and 4-Dissections of the Rogers–Ramanujan Continued Fraction and Its Reciprocal ».
  - Aucun titre ne mentionne une 3-dissection de R(q), alors que l'auteur a publié une 3-dissection pour
    la fraction continue cubique.
  - Le texte des chapitres n'a pas été lu (livre payant).
- **Andrews–Berndt, *Ramanujan's Lost Notebook*, Parties I et II, tables des matières.**
  - Les chapitres 2 à 6 de la Partie I portent sur R(q). Aucun titre ne mentionne de dissection.
  - La Partie II ne traite pas de R(q).
  - Le texte n'a pas été lu.
- **Berndt–Rebák, survey « The Rogers–Ramanujan continued fraction » (arXiv 2512.19952), lu en entier.**
  Aucune dissection modulo 3 n'y figure.
- **Mc Laughlin, arXiv 1906.11978, lu.**
  - Il obtient des m-dissections « automatiquement » à partir d'une identité issue de 1ψ1.
  - Il écrit que sa méthode ne donne aucune dissection des produits de module t = 5. Elle ne s'applique
    donc pas à R(q).
  - Il cite Lin (2013) pour les 3-dissections d'une fraction continue d'ordre 12, une autre fonction.
- **Chern–Tang, arXiv 2003.12707, lu.**
  Il cite les 5-dissections de Hirschhorn pour R(q) et 1/R(q), et ne mentionne pas de 3-dissection.
- **Paudel–Sellers–Wang, arXiv 2609.13131, lu.** Récurrences en quotients êta ; dissections modulo 5 seulement.
- **Raghava, arXiv 2610.10578, lu.** Signes des coefficients. Pour R(q), il ne cite que la 5-dissection de Hirschhorn.
- **Recherches web et alphaXiv** sur « 3-dissection » « Rogers–Ramanujan continued fraction ».
  Le seul résultat est la PR #37 de ce dépôt.

## Non fait

- **zbMATH Open :** les requêtes automatiques sont refusées (HTTP 403). MathSciNet n'est pas accessible.
  À faire depuis un navigateur : `ti:dissection & ti:Rogers-Ramanujan` et `ab:"3-dissection" & ab:"continued fraction"`.
- **Pages de Hirschhorn à l'UNSW :** HTTP 403 également.
- **Livres :** les chapitres 15 à 17 de *The Power of q* et le chapitre 2 du *Lost Notebook I* n'ont pas été lus.
  C'est l'endroit le plus probable pour un résultat non signalé dans un titre.
- **Articles non lus** (payants) : Lewis–Liu (2000), Hirschhorn (2011), Yao–Xia (2013), Chern–Tang (Bull. Aust. Math. Soc. 2021).
  Leurs résumés ne parlent que des dissections modulo 2, 4 et 5.

## Conclusion prudente

Les dissections publiées de R(q) sont celles de module 2, 4 et 5. Aucune 3-dissection de R(q) ou de 1/R(q)
n'a été trouvée dans les sources lues. L'outil standard de Mc Laughlin ne s'applique pas à ce module.

Le statut reste « prouvé, introuvable dans les sources consultées ». Pour aller plus loin :
1. interroger zbMATH depuis un navigateur ;
2. lire le chapitre 17 de *The Power of q* (en bibliothèque) ;
3. demander directement à un spécialiste (M. Hirschhorn, S. Chern, D. Tang, J. Sellers).

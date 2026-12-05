# 420-SF1-RE — Exercices notés 2

**Pondération :** 5 % de la note finale  
**Total :** 20 points + 2 points bonus  
**Travail :** individuel  
**Thème :** les mathématiques discrètes

Dans votre cours de mathématiques discrètes, vous voyez la logique, les ensembles et les relations, et vous faites la plupart des calculs à la main. Ici, vous allez écrire des fonctions Python qui les font pour vous.

---

## Consignes

- Complétez les fonctions du fichier `exercices_notes_2.py`. **Ne changez pas leur nom ni leurs paramètres.**
- Quand un exercice est terminé, décommentez ses tests à la fin du fichier, puis exécutez le fichier dans PyCharm. Si un `assert` échoue, votre fonction contient une erreur.
- Ajoutez des commentaires `#` qui expliquent votre raisonnement (pas seulement ce que fait chaque ligne).
- Écrivez votre nom et votre groupe en haut du fichier.
- Faites un *commit* et un *push* de votre travail avant la date de remise.
- Votre code doit respecter le guide de style **PEP 8**. Configurez d'abord PyCharm pour qu'il vous le signale (voir ci-dessous).

### Configurer la vérification PEP 8 dans PyCharm

1. Ouvrez les paramètres :
   - **Windows / Linux :** *File* → *Settings* (`Ctrl` + `Alt` + `S`)
   - **macOS :** *PyCharm* → *Settings* (`⌘` + `,`)
2. Allez dans *Editor* → *Inspections*.
3. Dans la zone de recherche en haut de la liste, tapez `PEP 8`.
4. Sous *Python*, cochez les deux inspections suivantes :
   - **PEP 8 coding style violation**
   - **PEP 8 naming convention violation**
5. Pour **chacune** des deux, sélectionnez-la puis, à droite, réglez **Severity** à **Weak Warning** (portée *In All Scopes*).
6. Cliquez sur *Apply*, puis sur *OK*.

Les problèmes de style sont alors soulignés dans l'éditeur. Passez la souris sur un soulignement pour lire le message. Pour vérifier tout le fichier d'un coup, utilisez *Code* → *Inspect Code…*

> ✅ Avant de remettre votre travail, assurez-vous que PyCharm n'affiche plus aucun avertissement PEP 8 dans `exercices_notes_2.py`. L'indicateur en haut à droite de l'éditeur doit être un crochet vert ou ne plus montrer d'avertissements.

---

## Exercice 1 — Logique propositionnelle (5 points)

En logique, l'**implication** `p → q` (« si p, alors q ») est fausse **seulement** quand `p` est vrai et `q` est faux. L'**équivalence** `p ↔ q` est vraie quand `p` et `q` ont la même valeur.

| Fonction | Description |
|---|---|
| `implique(p, q)` | Retourne la valeur de `p → q` (un booléen). |
| `equivalent(p, q)` | Retourne la valeur de `p ↔ q` (un booléen). |
| `en_lettre(valeur)` | Retourne `"V"` si `valeur` est `True`, sinon `"F"`. |
| `table_implication()` | Retourne la table de vérité de `p → q` sous forme d'une liste de 4 chaînes, dans cet ordre : |

```
V | V | V
V | F | F
F | V | V
F | F | V
```

> 💡 Utilisez deux boucles `for` imbriquées sur `[True, False]`, et réutilisez `implique` et `en_lettre`.

---

## Exercice 2 — Ensembles : les clubs du cégep (5 points)

Les inscriptions aux clubs sont stockées dans un dictionnaire : chaque nom de club est associé à l'**ensemble** de ses membres.

```python
clubs = {
    "robotique": {"Alice", "Bob", "Chloé", "Dany"},
    "échecs": {"Bob", "Émile", "Chloé"},
    "impro": {"Fatou", "Alice", "Bob"},
}
```

| Fonction | Description | Notion |
|---|---|---|
| `membres_communs(clubs, club1, club2)` | Retourne l'ensemble des personnes inscrites aux deux clubs. | A ∩ B |
| `tous_les_membres(clubs)` | Retourne l'ensemble de toutes les personnes inscrites à au moins un club. | A ∪ B ∪ C |
| `membres_exclusifs(clubs, club)` | Retourne l'ensemble des membres de `club` qui ne sont inscrits à **aucun autre** club. | A − B − C |
| `nb_clubs_par_personne(clubs)` | Retourne un dictionnaire qui associe chaque personne au nombre de clubs auxquels elle est inscrite. | |

> ⚠️ Vos fonctions ne doivent **pas modifier** le dictionnaire `clubs` reçu en paramètre.

---

## Exercice 3 — Relations (5 points)

Une relation sur un ensemble peut être représentée par un dictionnaire : chaque élément est associé à l'**ensemble des éléments avec lesquels il est en relation**.

Par exemple, la relation « est ami avec » :

```python
amitie = {"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}
# A est ami avec B, B est ami avec A et C, C est ami avec B
```

| Fonction | Retourne `True` si… |
|---|---|
| `est_reflexive(relation)` | chaque élément `a` est en relation avec lui-même. |
| `est_symetrique(relation)` | chaque fois que `a` est en relation avec `b`, `b` est aussi en relation avec `a`. |
| `est_transitive(relation)` | chaque fois que `a` est en relation avec `b` et `b` avec `c`, `a` est aussi en relation avec `c`. |
| `est_equivalence(relation)` | la relation est à la fois réflexive, symétrique et transitive. |

> 💡 Pour `est_transitive` : tout ce que `b` « atteint » doit aussi être atteint par `a`. Pensez à l'opérateur de sous-ensemble `<=` entre deux ensembles ou utilisez la fonction équivalente ``ensemble.issubset(autre_ensemble)``: retourne True si ensemble est un sous-ensemble de autre_ensemble.

---

## Exercice 4 — La suite de Syracuse (5 points)

On choisit un entier `n ≥ 1`, puis on répète la règle suivante :

- si `n` est pair, on le divise par 2;
- si `n` est impair, on le multiplie par 3 et on ajoute 1.

On s'arrête quand on arrive à 1. Par exemple, à partir de 6 : `6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1`.

Personne n'a encore réussi à prouver que la suite finit **toujours** par atteindre 1, peu importe le nombre de départ. C'est la *conjecture de Syracuse* (ou de Collatz), un problème ouvert en mathématiques.

| Fonction | Description |
|---|---|
| `suivant(n)` | Retourne le terme qui suit `n`. |
| `syracuse(n)` | Retourne la liste de tous les termes, de `n` jusqu'à `1` inclusivement. |
| `temps_de_vol(n)` | Retourne le nombre d'étapes pour atteindre 1 (ex. : 8 pour `n = 6`). |
| `altitude_maximale(n)` | Retourne la plus grande valeur atteinte pendant le vol. |
| `plus_long_vol(limite)` | Retourne le nombre de départ, entre 1 et `limite`, qui a le plus long temps de vol. En cas d'égalité, retournez le plus petit. |

> 💡 Utilisez une division entière (`//`) pour que les termes restent des `int`.

---

## Bonus — Graphique avec matplotlib (+2 points)

Complétez la fonction `tracer_vols(departs)`, qui reçoit une liste de nombres de départ et trace **sur un même graphique** une courbe pour chacun : l'étape en x et la valeur du terme en y.

Le graphique doit avoir :

- un titre;
- une étiquette pour chaque axe;
- une légende qui indique le nombre de départ de chaque courbe (ex. : `n = 7`).

> 💡 **Installation :** dans PyCharm, ouvrez *Python Packages* (en bas de la fenêtre), cherchez `matplotlib`, puis cliquez sur *Install*.  
> Les fonctions utiles : `plt.plot(valeurs, label="...")`, `plt.title(...)`, `plt.xlabel(...)`, `plt.ylabel(...)`, `plt.legend()`.

> Il y a des exemples de matplotlib dans le dépôt du cours dans la section https://github.com/plducharme/420-SF1-RE-A26/blob/main/extras/matplotlib/bases.py

---

## Grille de correction

| Critère | Points |
|---|---|
| Exercice 1 — fonctions correctes | 4 |
| Exercice 2 — fonctions correctes | 4 |
| Exercice 3 — fonctions correctes | 4 |
| Exercice 4 — fonctions correctes | 4 |
| Qualité du code : respect de PEP 8, noms clairs, commentaires pertinents, réutilisation des fonctions | 4 |
| **Total** | **20** |
| Bonus — graphique complet | +2 |

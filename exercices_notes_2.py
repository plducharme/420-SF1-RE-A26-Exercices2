# Exercices notés 2 — 420-SF1-RE
# Nom :

# ---------------------------------------------------------------
# Exercice 1 — Logique propositionnelle (5 points)
# ---------------------------------------------------------------

def implique(p, q):
    # À compléter
    pass


def equivalent(p, q):
    # À compléter
    pass


def en_lettre(valeur):
    # À compléter
    pass


def table_implication():
    # À compléter
    pass


# ---------------------------------------------------------------
# Exercice 2 — Ensembles : les clubs du cégep (5 points)
# ---------------------------------------------------------------

def membres_communs(clubs, club1, club2):
    # À compléter
    pass


def tous_les_membres(clubs):
    # À compléter
    pass


def membres_exclusifs(clubs, club):
    # À compléter
    pass


def nb_clubs_par_personne(clubs):
    # À compléter
    pass


# ---------------------------------------------------------------
# Exercice 3 — Relations (5 points)
# ---------------------------------------------------------------

def est_reflexive(relation):
    # À compléter
    pass


def est_symetrique(relation):
    # À compléter
    pass


def est_transitive(relation):
    # À compléter
    pass


def est_equivalence(relation):
    # À compléter
    pass


# ---------------------------------------------------------------
# Exercice 4 — La suite de Syracuse (5 points)
# ---------------------------------------------------------------

def suivant(n):
    # À compléter
    pass


def syracuse(n):
    # À compléter
    pass


def temps_de_vol(n):
    # À compléter
    pass


def altitude_maximale(n):
    # À compléter
    pass


def plus_long_vol(limite):
    # À compléter
    pass


# ---------------------------------------------------------------
# Bonus — Graphique matplotlib (+2 points)
# ---------------------------------------------------------------

def tracer_vols(departs):
    # À compléter (voir l'énoncé)
    pass


# ---------------------------------------------------------------
# Tests — ne pas modifier
# Décommentez les tests d'un exercice quand vous l'avez terminé.
# ---------------------------------------------------------------

if __name__ == "__main__":
    # Exercice 1
    # assert implique(True, False) is False
    # assert implique(False, False) is True
    # assert implique(True, True) is True
    # assert equivalent(False, False) is True
    # assert equivalent(True, False) is False
    # assert table_implication() == ["V | V | V", "V | F | F", "F | V | V", "F | F | V"]

    # Exercice 2
    clubs = {
        "robotique": {"Alice", "Bob", "Chloé", "Dany"},
        "échecs": {"Bob", "Émile", "Chloé"},
        "impro": {"Fatou", "Alice", "Bob"},
    }
    # assert membres_communs(clubs, "robotique", "échecs") == {"Bob", "Chloé"}
    # assert membres_communs(clubs, "échecs", "impro") == {"Bob"}
    # assert tous_les_membres(clubs) == {"Alice", "Bob", "Chloé", "Dany", "Émile", "Fatou"}
    # assert membres_exclusifs(clubs, "robotique") == {"Dany"}
    # assert membres_exclusifs(clubs, "impro") == {"Fatou"}
    # assert clubs["robotique"] == {"Alice", "Bob", "Chloé", "Dany"}  # le dictionnaire ne doit pas être modifié
    # assert nb_clubs_par_personne(clubs) == {
    #     "Alice": 2, "Bob": 3, "Chloé": 2, "Dany": 1, "Émile": 1, "Fatou": 1
    # }

    # Exercice 3
    egalite = {1: {1}, 2: {2}, 3: {3}}
    amitie = {"A": {"B"}, "B": {"A", "C"}, "C": {"B"}}
    plus_petit_ou_egal = {1: {1, 2, 3}, 2: {2, 3}, 3: {3}}
    meme_parite = {1: {1, 3}, 2: {2}, 3: {1, 3}}
    # assert est_reflexive(egalite) is True
    # assert est_reflexive(amitie) is False
    # assert est_symetrique(amitie) is True
    # assert est_symetrique(plus_petit_ou_egal) is False
    # assert est_transitive(plus_petit_ou_egal) is True
    # assert est_transitive(amitie) is False
    # assert est_equivalence(meme_parite) is True
    # assert est_equivalence(plus_petit_ou_egal) is False

    # Exercice 4
    # assert suivant(6) == 3
    # assert suivant(3) == 10
    # assert syracuse(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    # assert syracuse(1) == [1]
    # assert temps_de_vol(6) == 8
    # assert temps_de_vol(27) == 111
    # assert altitude_maximale(6) == 16
    # assert altitude_maximale(27) == 9232
    # assert plus_long_vol(10) == 9
    # assert plus_long_vol(100) == 97

    # Bonus (décommentez pour afficher le graphique)
    # tracer_vols([6, 7, 9])

    print("Fin des tests")

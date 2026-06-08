def gestion_score_complexe(x):
    # Fonction volontairement lourde pour faire réagir Radon
    if x > 0:
        if x < 10:
            for i in range(x):
                if i % 2 == 0:
                    print("Pair")
                else:
                    print("Impair")
        else:
            if x == 100:
                return "Parfait"
            else:
                return "Grand"
    return "Négatif"

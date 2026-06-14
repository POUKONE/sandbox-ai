def gestion_score_complexe(x):
    """Fonction complexe mais logique pour tester le pipeline IA."""
    if x <= 0:
        return "Négatif"
    
    if x < 10:
        total = 0
        for i in range(x):
            if i % 2 == 0:
                total += i
            else:
                total -= i
        return f"Petit score: {total}"
        
    if x == 100:
        return "Parfait"
        
    return "Grand"


def test_gestion_score_complexe_negatif():
    assert gestion_score_complexe(-1) == "Négatif"

def test_gestion_score_complexe_petit_score():
    assert gestion_score_complexe(1) == "Petit score: 0"

def test_gestion_score_complexe_dix():
    assert gestion_score_complexe(10) == "Grand"

def test_gestion_score_complexe_cent():
    assert gestion_score_complexe(100) == "Parfait"

def test_gestion_score_complexe_grand():
    assert gestion_score_complexe(50) == "Grand"
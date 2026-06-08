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

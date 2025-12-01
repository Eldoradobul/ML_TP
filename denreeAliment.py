# Import des librairies
import pandas as pd
from itertools import combinations

# === 1. Chargement du dataset ===
data = {
    "Id": [1,2,3,4,5,6,7,8,9,10],
    "Haricot": [1,1,0,1,0,1,0,0,1,1],
    "Tomate": [0,1,1,1,1,0,1,1,0,0],
    "Farine": [1,0,1,0,1,1,0,0,1,0],
    "Mais": [1,1,1,1,0,1,1,0,1,0],
    "Niebe": [0,1,1,0,1,0,1,1,0,0],
    "Spaghetti": [0,1,1,1,0,0,1,1,0,1],
    "Riz": [1,0,1,1,0,1,1,1,0,1],
    "Poisson": [1,0,0,1,1,1,1,0,1,0],
    "Poulet": [0,1,1,0,0,1,0,1,1,0],
    "Huile": [1,1,0,1,1,1,1,1,0,1]
}

df = pd.DataFrame(data)
df.to_csv("denreAliment.csv",index=False)

# === 2. Fonctions de calcul des métriques ===
def support(df, items):
    """Support = proportion de transactions contenant l'itemset"""
    subset = df[list(items)]
    return (subset.sum(axis=1) == len(items)).mean()

def confidence(df, A, B):
    """Confiance = P(B|A)"""
    sup_A = support(df, A)
    sup_AB = support(df, A + B)
    return sup_AB / sup_A if sup_A > 0 else 0

def lift(df, A, B):
    """Lift = Confiance / Support(B)"""
    conf = confidence(df, A, B)
    sup_B = support(df, B)
    return conf / sup_B if sup_B > 0 else 0

def conviction(df, A, B):
    """Conviction = (1 - Support(B)) / (1 - Confiance)"""
    conf = confidence(df, A, B)
    sup_B = support(df, B)
    return (1 - sup_B) / (1 - conf) if conf < 1 else float('inf')

def leverage(df, A, B):
    """Leverage = Support(A∧B) - Support(A)*Support(B)"""
    sup_AB = support(df, A + B)
    sup_A = support(df, A)
    sup_B = support(df, B)
    return sup_AB - (sup_A * sup_B)

# === 3. Exemple de calcul sur quelques règles ===
rules = [
    (["Tomate"], ["Spaghetti"]),
    (["Niebe"], ["Spaghetti"]),
    (["Poulet"], ["Huile"]),
    (["Poisson"], ["Haricot"]),
    (["Mais"], ["Riz"]),
    (["Riz"], ["Huile"]),
    (["Tomate"], ["Niebe"])
]

results = []
for A, B in rules:
    results.append({
        "Règle": f"{A} ⇒ {B}",
        "Support": round(support(df, A+B), 2),
        "Confiance": round(confidence(df, A, B), 2),
        "Lift": round(lift(df, A, B), 2),
        "Conviction": round(conviction(df, A, B), 2),
        "Leverage": round(leverage(df, A, B), 2)
    })

# === 4. Affichage du tableau des métriques ===
results_df = pd.DataFrame(results)
print(results_df)

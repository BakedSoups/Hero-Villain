"""
assignment3.py - CS 362/562 Assignment 3: Hero Villain
Determines the faction of each Rocinante crew member using propositional logic.
Variables follow the pattern Character_is_Faction (True iff that assignment holds).
"""

from logic import *

characters = ["Holden", "Kamal", "Miller", "Nagata"]
factions   = ["Belters", "OPA", "MCRN", "UnitedNations"]

# One Boolean variable per (character, faction) pair  16 total
var = {}
for ch in characters:
    var[ch] = {}
    for fa in factions:
        var[ch][fa] = Variable(f"{ch}_is_{fa}")

# Bijection constraints: each character gets exactly one faction and vice versa
structural_constraints = []

for ch in characters:
    # At least one faction must be true
    faction_vars = []
    for fa in factions:
        faction_vars.append(var[ch][fa])
    structural_constraints.append(Or(*faction_vars))

    # No two factions can both be true
    no_two = []
    for i, fa1 in enumerate(factions):
        for fa2 in factions[i+1:]:
            no_two.append(~(var[ch][fa1] & var[ch][fa2]))
    structural_constraints.append(And(*no_two))

for fa in factions:
    # At least one character must hold this faction
    char_vars = []
    for ch in characters:
        char_vars.append(var[ch][fa])
    structural_constraints.append(Or(*char_vars))

    # No two characters can share the same faction
    no_two = []
    for i, ch1 in enumerate(characters):
        for ch2 in characters[i+1:]:
            no_two.append(~(var[ch1][fa] & var[ch2][fa]))
    structural_constraints.append(And(*no_two))

# The three explicit facts from the assignment
fact_nagata_belters_or_opa = var["Nagata"]["Belters"] | var["Nagata"]["OPA"]
fact_miller_not_mcrn       = ~var["Miller"]["MCRN"]
fact_holden_united_nations = var["Holden"]["UnitedNations"]

domain_knowledge = [
    fact_nagata_belters_or_opa,
    fact_miller_not_mcrn,
    fact_holden_united_nations,
]

# Build and solve the knowledge base
knowledge_base = And(*(structural_constraints + domain_knowledge))
all_rows = truth_table_rows(sorted(knowledge_base.variables()))

models = []
for row in all_rows:
    if knowledge_base.evaluate(**row):
        models.append(row)

if not models:
    print("Unsatisfiable  check constraints.")
else:
    print(f"Models found: {len(models)}\n")
    print(f"{'Character':<12} {'Faction'}")
    for ch in characters:
        determined = []
        possible = []
        for fa in factions:
            key = f"{ch}_is_{fa}"
            if all(m[key] for m in models):
                determined.append(fa)
            elif any(m[key] for m in models):
                possible.append(fa)
        label = determined[0] if determined else " or ".join(possible)
        print(f"{ch:<12} {label}")
#FUNCTION
def kulczynski(frequent_itemsets_df, antecedent, consequent):
    union_set = antecedent | consequent

    try:
        supp_A = frequent_itemsets_df.loc[
            frequent_itemsets_df['itemsets'] == antecedent, 'support'
        ].values[0]

        supp_C = frequent_itemsets_df.loc[
            frequent_itemsets_df['itemsets'] == consequent, 'support'
        ].values[0]

        supp_AC = frequent_itemsets_df.loc[
            frequent_itemsets_df['itemsets'] == union_set, 'support'
        ].values[0]

    except IndexError:
        raise ValueError("Required itemset not found in frequent itemsets dataframe.")

    conf_A_to_C = supp_AC / supp_A if supp_A > 0 else 0
    conf_C_to_A = supp_AC / supp_C if supp_C > 0 else 0

    return 0.5 * (conf_A_to_C + conf_C_to_A)


import pandas as pd

# TEST DATASET
data = [
    (frozenset({'A'}), 0.6),
    (frozenset({'B'}), 0.5),
    (frozenset({'C'}), 0.2),
    (frozenset({'A', 'B'}), 0.3),
    (frozenset({'A', 'C'}), 0.12),
    (frozenset({'B', 'C'}), 0.08),
]

df = pd.DataFrame(data, columns=['itemsets', 'support'])

# TESTING
#case 1
ante = frozenset({'A'})
cons = frozenset({'B'})

kulc1 = kulczynski(df, ante, cons)
print("Kulczynski(A → B):", kulc1)

#case 2
ante = frozenset({'B'})
cons = frozenset({'C'})

kulc2 = kulczynski(df, ante, cons)
print("Kulczynski(B → C):", kulc2)

#case 3
ante = frozenset({'A'})
cons = frozenset({'C'})

kulc3 = kulczynski(df, ante, cons)
print("Kulczynski(A → C):", kulc3)



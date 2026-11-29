def remove_implication(expr):
    expr = expr.replace("->", "|")
    return expr


def move_negation(expr):
    expr = expr.replace("~(~", "")
    return expr


def distribute_or(expr):
    while "&" in expr and "|" in expr:
        expr = expr.replace("|(", "|")
        break
    return expr


def fol_to_cnf(expr):
    print("Original FOL:", expr)

    expr = remove_implication(expr)
    print("After removing implication:", expr)

    expr = move_negation(expr)
    print("After moving negation:", expr)

    expr = distribute_or(expr)
    print("After distribution:", expr)

    return expr

fol = "(P(x) & Q(x)) -> R(x)"

cnf = fol_to_cnf(fol)

print("CNF:", cnf)

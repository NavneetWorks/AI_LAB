def resolve(c1, c2):
    for literal in c1:
        if literal.startswith("~"):
            opposite = literal[1:]
        else:
            opposite = "~" + literal

        if opposite in c2:
            new_clause = [x for x in c1 if x != literal]
            new_clause += [x for x in c2 if x != opposite]

            return new_clause

    return None

def resolution(clauses):

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                result = resolve(clauses[i], clauses[j])

                if result == []:
                    print("Empty clause obtained")
                    print("Goal Proved!")
                    return True

                if result is not None:
                    if result not in clauses and result not in new_clauses:
                        new_clauses.append(result)

        if not new_clauses:
            print("Goal Not Proved")
            return False

        clauses.extend(new_clauses)

clauses = [
    ["A", "B"],
    ["~A", "C"],
    ["~B"],
    ["~C"]
]

resolution(clauses)

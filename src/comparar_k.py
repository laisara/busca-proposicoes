from buscar import buscar

PERGUNTAS = [
    "O que existe sobre violência doméstica?",
    "proteção às mulheres",
    "Qual a capital da França?",
]

for pergunta in PERGUNTAS:
    print("=" * 70)
    print("PERGUNTA:", pergunta)
    for k in (5, 7, 10):
        print(f"\n--- k = {k} ---")
        for i, (id_, sigla, numero, texto, dist) in enumerate(buscar(pergunta, k), 1):
            print(f"{i:>2}. {dist:.3f} | {sigla} {numero} | {texto[:90]}")




            
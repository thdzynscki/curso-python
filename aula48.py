# Laço externo: i assume os valores 0, 1, 2, ..., 9 (range(10) vai de 0 até 9)
for i in range(10):

    # Quando i for 2, entra neste if
    if i == 2:
        print('i é 2, pulando...')
        # continue: pula o RESTANTE desta volta e vai direto para o próximo i (3).
        # Ou seja, o if do 8 e o laço interno NÃO rodam quando i é 2.
        continue

    # Quando i for 8, entra neste if
    if i == 8:
        print('i é 8, seu else não executará')
        # break: encerra o laço externo por completo, nem chega no i = 9.
        # Como o laço foi interrompido, o else lá embaixo NÃO é executado.
        break

    # Laço interno: j assume os valores 1 e 2 (range(1, 3) vai de 1 até 2)
    # Roda inteiro a cada volta do laço externo, exceto quando i == 2 (por causa do continue)
    for j in range(1, 3):
        print(i, j)  # imprime o i atual e o j atual, ex: "0 1"

# O else está alinhado com o for EXTERNO, então pertence a ele.
# O else de um for só executa se o laço terminar normalmente, sem ser interrompido por break.
# Aqui o break acontece quando i == 8, então este bloco nunca roda.
else:
    print('For completo com sucesso!')
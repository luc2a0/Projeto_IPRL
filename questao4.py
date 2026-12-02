
def distribuicao_temp(sucessores, T):
    distribuicao = {}
    total = 0

    for palavra in sucessores:
        peso = sucessores[palavra] ** (1/T)
        distribuicao[palavra] = peso
        total += peso

    for palavra in distribuicao:
        distribuicao[palavra] = distribuicao[palavra] / total

    return distribuicao


"""
Percorremos o dicionário de sucessores e calculamos
o peso de cada palavra, elevando a sua contagem
a 1/T.

Somamos todos os pesos e, posteriormente, dividimos
cada peso pelo total, obtendo as probabilidades.

Devolvemos um dicionário com as palavras e as
respetivas probabilidades.
"""


# 4.1 b)

def escolher_proxima_temp(sucessores, T):
    distribuicao = distribuicao_temp(sucessores, T)

    r = random.random()
    acumulado = 0

    for palavra in distribuicao:
        acumulado += distribuicao[palavra]

        if r < acumulado:
            return palavra

    return palavra


"""
Calculamos a distribuição de probabilidades
considerando a temperatura indicada.

Sorteamos um número aleatório entre 0 e 1
e percorremos o dicionário, acumulando as
probabilidades.

Devolvemos a primeira palavra cujo acumulado
ultrapassa o número sorteado, utilizando assim
o método da roleta.

O último return evita problemas de arredondamento.
"""


def gerar_temp(modelo, T, max_tokens=40):
    contextos_iniciais = []

    for contexto in modelo:
        if contexto[0] == ".":
            valido = True

            for x in contexto[1:]:
                if x in FIM:
                    valido = False

            if valido:
                contextos_iniciais.append(contexto)

    if len(contextos_iniciais) == 0:
        return []

    contexto = random.choice(contextos_iniciais)
    frase = list(contexto[1:])[:max_tokens]

    while len(frase) < max_tokens:

        if contexto not in modelo:
            break

        sucessores = modelo[contexto]

        novo = escolher_proxima_temp(sucessores, T)

        frase.append(novo)

        contexto = contexto[1:] + (novo,)

        if novo in FIM:
            break

    return frase


"""
Utilizamos o mesmo algoritmo de geração de frases
desenvolvido na questão 3.2.

A diferença consiste na escolha dos sucessores,
que agora é realizada pela função escolher_proxima_temp,
considerando o parâmetro T.

O contexto continua a deslizar a cada iteração,
mantendo sempre o mesmo número de tokens.

As condições de paragem permanecem iguais às
da função gerar.
"""



def comparar_temperaturas(tokens):
    modelo = construir_modelo(tokens, 2)

    temperaturas = [0.3, 1, 2]

    for T in temperaturas:
        print("Temperatura:", T)

        for i in range(3):
            frase = gerar_temp(modelo, T)
            print(formatar(frase))

        print()


"""
Com T = 0.3, o modelo privilegia os sucessores
mais frequentes, produzindo um texto mais
conservador e previsível.

Com T = 1, são utilizadas as probabilidades
originais do modelo.

Com T = 2, os sucessores menos frequentes
possuem maior probabilidade relativamente
à distribuição original.

Quando T tende para zero, a probabilidade
concentra-se nos sucessores mais frequentes.

Quando T tende para infinito, as probabilidades
aproximam-se de uma distribuição uniforme.
"""


def guardar_texto(texto, nome):
    with open(nome, "w", encoding="utf-8") as f:
        f.write(texto)


"""
Abrimos o ficheiro em modo de escrita, utilizando
a codificação UTF-8.

Escrevemos o texto recebido como parâmetro
através do método write.

O with garante que o ficheiro é fechado
automaticamente após a escrita.
"""




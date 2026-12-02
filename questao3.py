import random

FIM = (".", "!", "?")


def construir_modelo(tokens, n):
    Modelo = {}

    for i in range(0, len(tokens) - n):
        contexto = tokens[i:i+n]
        contexto = tuple(contexto)
        proximo = tokens[i+n]

        d = {}

        if contexto not in Modelo:
            Modelo[contexto] = d

        if proximo in Modelo[contexto]:
            Modelo[contexto][proximo] += 1
        else:
            Modelo[contexto][proximo] = 1

    return Modelo


"""
Percorremos a lista de tokens utilizando os índices.
Através de slicing, obtemos um contexto de tamanho n
e convertemos esse contexto num tuplo.

Identificamos o token seguinte e criamos um dicionário
interno caso o contexto ainda não exista no modelo.

Por fim, contamos as ocorrências de cada sucessor
associado ao respetivo contexto e devolvemos o modelo.
"""



def gerar(modelo, max_tokens=40):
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
        novo = escolher_proxima(sucessores)

        frase.append(novo)

        contexto = contexto[1:] + (novo,)

        if novo in FIM:
            break

    return frase


"""
Inicialmente, percorremos o modelo para identificar
os contextos que começam com um ponto e não possuem
outros sinais de fim de frase.

Escolhemos aleatoriamente um desses contextos e
criamos a lista inicial da frase.

Utilizamos escolher_proxima para selecionar cada
sucessor e atualizamos o contexto, retirando o
primeiro token e acrescentando o novo.

O processo termina quando encontramos um sinal de
fim de frase, atingimos o limite de tokens ou
encontramos um contexto inexistente no modelo.
"""



def testar_geracao(tokens):

    for n in range(1, 4):
        modelo = construir_modelo(tokens, n)
        erros = 0

        for j in range(100):
            frase = gerar(modelo)
            sequencia = ["."] + frase

            for i in range(len(sequencia) - n):
                contexto = tuple(sequencia[i:i+n])
                proximo = sequencia[i+n]

                if contexto not in modelo:
                    erros += 1

                elif proximo not in modelo[contexto]:
                    erros += 1

        print("Ordem:", n, "- Erros:", erros)


"""
Para cada ordem do modelo, geramos 100 frases.

Acrescentamos um ponto no início de cada frase e
percorremos as janelas de n + 1 tokens consecutivos.

Verificamos se cada contexto existe no modelo e se
o token seguinte pertence aos seus sucessores.

Contabilizamos e apresentamos os erros encontrados.
"""



def gerar_texto_n(modelo, n_frases):
    frases = []

    for i in range(n_frases):
        frase = gerar(modelo)
        texto = formatar(frase)
        frases.append(texto)

    return " ".join(frases)


"""
Geramos a quantidade de frases indicada pelo
parâmetro n_frases.

Cada frase é produzida pela função gerar e
convertida numa string pela função formatar.

Guardamos as frases numa lista e utilizamos join
para reuni-las numa única string.
"""



def comparar_modelos(tokens):

    for n in range(1, 5):
        modelo = construir_modelo(tokens, n)
        texto_gerado = gerar_texto_n(modelo, 5)

        print("Modelo de ordem", n)
        print(texto_gerado)
        print()




"""
À medida que n aumenta, o modelo passa a considerar
um contexto maior para escolher o próximo token.

Consequentemente, as frases tendem a apresentar maior
coerência gramatical, mas o modelo possui menos
possibilidades de escolha.

Um modelo de ordem 2 ou 3 poderá apresentar um
equilíbrio interessante entre coerência e originalidade.
"""




"""
Com valores elevados de n, os contextos tornam-se
mais específicos e possuem geralmente menos sucessores.

Por esse motivo, o modelo tende a reproduzir sequências
maiores de palavras presentes no livro original.

O modelo pode combinar diferentes sequências, mas
quanto maior for n, maior será a tendência de copiar
partes do texto utilizado na sua construção.
"""



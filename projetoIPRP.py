import random


linhas_count = 0      
letra_count = 0

def extrair_corpo(nome_fich):
    global linhas_count, letra_count
    
    texto_livro = ""
       
    gatilho = ("START", "OF")
    desativa = ("END", "OF")
    gravando = False

    linhas_lista = []

    with open(nome_fich, "r", encoding="utf-8") as fich:
        for linha in fich:
            linha_limpa = linha.strip()
            
            if all(palavra in linha_limpa for palavra in gatilho):
                gravando = True
                continue
                
            if all(palavra in linha_limpa for palavra in desativa):
                gravando = False
                break
                
            if gravando:
                texto_livro += linha_limpa + "\n"  
                linhas_lista.append(linha_limpa)  # Guardamos a linha na lista
                linhas_count += 1                     
                letra_count += len(linha_limpa)    
                
    # Adicionado linhas_lista ao return para corresponder às 4 variáveis de saída
    return texto_livro, linhas_count, letra_count, linhas_lista






def tokenizar(texto_livro):
    minusculas_texto = texto_livro.lower()
    token = []
    palavra_atual = ""  # Corrigido o nome da variável de "palvara_atual" para "palavra_atual"

    i = 0
    while i < len(minusculas_texto):
        caracter = minusculas_texto[i]

        if caracter.isalpha() or (caracter in "-'" and palavra_atual != "" and i + 1 < len(minusculas_texto) and minusculas_texto[i + 1].isalpha()):
            palavra_atual += caracter
        else:    
            if palavra_atual != "":
                token.append(palavra_atual)
                palavra_atual = ""

            if caracter in ".,!?":
                token.append(caracter)
                while i + 1 < len(minusculas_texto) and minusculas_texto[i + 1] == caracter:
                    i += 1

        i += 1  
    if palavra_atual != "":
        token.append(palavra_atual)
    return token

texto_extraido, total_linhas, total_letras, linhas = extrair_corpo("amor_e_perdicao.txt")

livro_inteiro_str = "\n".join(linhas)

tokens_livro = tokenizar(livro_inteiro_str)

print("Total de linhas:", linhas_count)
print("Total de letras:", letra_count)

print("Número total de tokens no livro:", len(tokens_livro))

def contar_frequencias(lista_tokens):
    dicionario = {}
    
    for token in lista_tokens:
        if token in dicionario:
            dicionario[token] += 1
        else:
            dicionario[token] = 1
            
    return dicionario

impressoes = 10   
tokens_livro = tokenizar(livro_inteiro_str)

frequencias_livro = contar_frequencias(tokens_livro)

print("Número de Frêquencias:", dict(list(frequencias_livro.items())[:impressoes]))

def top_n(frequencias_livro, n):
    if n <= 0:
        return []

    copia = frequencias_livro.copy()
    resultado = []

    while len(resultado) < n and len(copia) > 0:
        melhor_chave = None
        maior_freq = None

        for chave, freq in copia.items():
            if maior_freq is None or freq > maior_freq:
                maior_freq = freq
                melhor_chave = chave

        resultado.append((melhor_chave, maior_freq))
        del copia[melhor_chave]

    return resultado

impressoes = 10  
mais_frequentes = top_n(frequencias_livro, impressoes)
print(f"Top {impressoes} mais frequentes:", mais_frequentes)

def construir_bigramas(tokens):
    bigramas = {}
    
    for i in range(len(tokens) - 1):
        atual = tokens[i]
        seguinte = tokens[i + 1]

        if atual not in bigramas:
            bigramas[atual] = {}

        if seguinte not in bigramas[atual]:
            bigramas[atual][seguinte] = 0

        bigramas[atual][seguinte] += 1

    return bigramas


modelo_bigramas = construir_bigramas(tokens_livro)

palavra = "mar"
print(f"Bigramas de '{palavra}':", modelo_bigramas.get(palavra, {}))

def probabilidade(modelo ,a, b):
    if a not in modelo:
        prob = 0.0
        return prob

    sucessores = modelo[a]
    vezes_b = sucessores.get(b, 0)

    total_a = sum(sucessores.values())
    return vezes_b/total_a
prob =probabilidade  (modelo_bigramas,"mar",",")

print("Probabilidade de (,) após a palavra (mar):\n", prob)


def escolher_proxima (sucessores): 
    teste = []

    for chave,valor_chave in sucessores.items():
        for _ in range(valor_chave):
            teste.append(chave)

    total = len(teste)

    sorteio = random.randint(0,total - 1)
    contagem = teste[sorteio]
    return contagem

print_contagem = escolher_proxima(frequencias_livro) 
print(print_contagem)

SINAIS_FIM = {".", "!", "?"}


def gerar_frase(modelo, max_tokens=30):
    if not modelo or "." not in modelo or not modelo["."]: # vê se o dicio não tem como chave '.'
        return []

    primeira = escolher_proxima(modelo["."])
    if primeira is None:
        return []
    else:
        frase = [primeira]

    while len(frase) < max_tokens:
        atual = frase[-1]

        if atual in SINAIS_FIM:
            break

        sucessores = modelo.get(atual, {})
        if not sucessores:
            break

        proxima = escolher_proxima(sucessores)
        if proxima is None:
            break

        frase.append(proxima)

    return frase



for i in range(1, 6):
    frase_tokens = gerar_frase(modelo_bigramas, max_tokens=30)
    print(f"Frase {i}:", frase_tokens)

def formatar(tokens):
    frase_legivel = ''
    SINAIS = {".", "!", "?","," }
    for i in range(len(tokens)):
        palavra = tokens[i]

        if i + 1 < len(tokens) and tokens[i + 1] in SINAIS:
            frase_legivel += palavra
        else:
            frase_legivel += palavra
            frase_legivel += ' '   
        

    return frase_legivel.capitalize().strip()

for i in range(1, 6):
    frase_tokens = gerar_frase(modelo_bigramas, max_tokens=30)
    frade_sentido = formatar(frase_tokens)
    print(f"Frase número {i} com sentido Lógico:",frade_sentido)



def construir_modelo(tokens, n):
    modelo = {}
    for i in range(0, len(tokens) - n):
        contexto = tokens[i:i+n]
        contexto = tuple(contexto)
        proximo = tokens[i+n]
        d = {}
        if contexto not in modelo:
            modelo[contexto] = d
        if proximo in modelo[contexto]:
            modelo[contexto][proximo] += 1
        else:
            modelo[contexto][proximo] = 1

    return modelo


def gerar(modelo, max_tokens=40):
    lista_frase = []
    for contexto in modelo:
        if contexto[0] == ".":
            valido = True
            for i in range(1, len(contexto)):
                if contexto[i] in ".?!":
                    valido = False 
            if valido == True:
                lista_frase.append(contexto)
    if lista_frase == []:
        return []
    contexto = random.choice(lista_frase)
    frase = list(contexto[1:])[:max_tokens]
    while len(frase) < max_tokens:
        if contexto not in modelo:
            break 
        sucessores = modelo[contexto]
        novo = escolher_proxima (sucessores)
        frase.append(novo)
        contexto = contexto[1:] + (novo, )
        if novo in ".?!":
            break
    return frase 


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

def gerar_texto_n(modelo, n_frases):
    Lista_frases = []
    for _ in range(n_frases):
        frase = gerar(modelo, max_tokens=40)
        valor = formatar(frase)
        Lista_frases.append(valor)
    resultado = " ".join(Lista_frases)
    return resultado


def comparar_modelos(tokens):
    for n in range(1, 5):
        modelo = construir_modelo(tokens, n)
        texto = gerar_texto_n(modelo, 5)

        print("Modelo de ordem:", n)
        print(texto)
        print()



def distribuicao_temp(sucessores, T): 
    d_temperatura = {}
    soma = 0
    for x in sucessores:
        d_temperatura[x] = sucessores[x]**(1/T)
        soma += d_temperatura[x]
    for x in d_temperatura:
        d_temperatura[x] = d_temperatura[x]/soma

    return d_temperatura

def escolher_proxima_temp(sucessores, T):
    aleatorio = random.random()
    d_temp = distribuicao_temp(sucessores, T)
    soma = 0 
    for x in d_temp:
        soma += d_temp[x]
        if soma > aleatorio:
            return x
    return x

def gerar_temp(modelo, T, max_tokens=40):
        lista_frase = []
        for contexto in modelo:
            if contexto[0] == ".":
                valido = True
                for i in range(1, len(contexto)):
                    if contexto[i] in ".?!":
                        valido = False 
                if valido == True:
                    lista_frase.append(contexto)
        if lista_frase == []:
            return []
        contexto = random.choice(lista_frase)
        frase = list(contexto[1:])[:max_tokens]
        while len(frase) < max_tokens:
            if contexto not in modelo:
                break 
            sucessores = modelo[contexto]
            novo = escolher_proxima_temp(sucessores, T)
            frase.append(novo)
            contexto = contexto[1:] + (novo, )
            if novo in ".?!":
                break
        return frase 

def comparar_temperaturas(tokens):
    Lista_temperaturas = [0.3, 1, 2]
    modelo = construir_modelo(tokens, 2)

    for x in Lista_temperaturas:
        print("Temperatura:", x)

        for y in range(3):
            frase = gerar_temp(modelo, x)
            valor = formatar(frase)
            print(valor)

        print()

def guardar_texto(texto, nome):
    with open(nome, "w", encoding="utf-8") as f:
        f.write(texto)


def produzir_texto_final(tokens, n, T):
    modelo = construir_modelo(tokens, n)
    Lista_frases = []
    tentativas = 0 
    while len(Lista_frases) < 10 and tentativas < 1000:
        tentativas += 1
        frase = gerar_temp(modelo, T, max_tokens=40)
        if len(frase) > 0 and frase[-1] in ".?!":
            frase_formatada = formatar(frase)
            Lista_frases.append(frase_formatada)
    if len(Lista_frases) < 10:
        print("Não foi possível gerar 10 frases completas.")
        return ""
    texto_final = " ".join(Lista_frases)
    return texto_final

testar_geracao(tokens_livro)
comparar_modelos(tokens_livro)
comparar_temperaturas(tokens_livro)


n = 3
T = 0.8

texto_final = produzir_texto_final(tokens_livro, n, T)

if texto_final != "":
    print("\nTexto final:")
    print(texto_final)
    guardar_texto(texto_final, "meu_texto.txt")

import math
import re


# INTERPRETADOR DE EQUAÇÕES
def interpretar_lado(expressao):
    expressao = expressao.replace(" ", "").replace("²", "^2")
    termos = re.findall(r"[+-]?[^+-]+", expressao)

    a = 0
    b = 0
    c = 0

    for termo in termos:

        if termo.endswith("x^2"):
            coeficiente = termo[:-3].replace("*", "")

            if coeficiente in ("", "+"):
                coeficiente = 1
            elif coeficiente == "-":
                coeficiente = -1
            else:
                coeficiente = float(coeficiente)

            a += coeficiente

        elif termo.endswith("x"):
            coeficiente = termo[:-1].replace("*", "")

            if coeficiente in ("", "+"):
                coeficiente = 1
            elif coeficiente == "-":
                coeficiente = -1
            else:
                coeficiente = float(coeficiente)

            b += coeficiente

        else:
            c += float(termo)

    return a, b, c


# FUNÇÃO PRINCIPAL DA CALCULADORA
def calcular(equacao):

    try:
        esquerda, direita = equacao.split("=")

        a1, b1, c1 = interpretar_lado(esquerda)
        a2, b2, c2 = interpretar_lado(direita)

        # PASSANDO TUDO PARA O LADO ESQUERDO
        a = a1 - a2
        b = b1 - b2
        c = c1 - c2

        # VERIFICANDO SE É EQUAÇÃO DO SEGUNDO GRAU
        if a == 0:
            return {"erro": "Isso não é uma equação do segundo grau."}

        # CÁLCULO DO DELTA
        delta = b**2 - 4*a*c

        # DELTA POSITIVO
        if delta > 0:
            raiz_delta = math.sqrt(delta)

            bask = (-b + raiz_delta) / (2*a)
            bask2 = (-b - raiz_delta) / (2*a)

            return {
                "delta": round(delta, 4),
                "raiz1": round(bask, 4),
                "raiz2": round(bask2, 4)
            }

        # DELTA IGUAL A ZERO
        elif delta == 0:
            bask = -b / (2*a)

            return {
                "delta": delta,
                "raiz1": round(bask, 4),
                "mensagem": "Existe uma única raiz real."
            }

        # DELTA NEGATIVO
        else:
            return {
                "delta": round(delta, 4),
                "mensagem": "Delta negativo: não existem raízes reais."
            }

    except (ValueError, TypeError, ZeroDivisionError):
        return {"erro": "Erro: verifique a equação digitada."}

import random

def jogo_adivinhacao():
    numero_secreto = random. randint(1,100)

    while True:
        try:
            palpite = int(input("Tente adivinhar (1-100): "))
            if palpite <1 or palpite > 100:
                raise ValueError("Número fora do intervalo! Digite entre 1 e 100.")
            elif palpite < numero_secreto:
                print("Muito baixo! Tente novamente: ")
            elif palpite > numero_secreto:
                print("Muito alto!Tente novamente: ")
            else:
                print("Parabéns! Você acertou o número {numero_secreto}")

                break
        except ValueError as e:
            print(f"Entrada inválida: {e}")

jogo_adivinhacao()
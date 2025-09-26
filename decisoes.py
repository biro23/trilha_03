#numero = int(input("Digite um número: "))

#if numero > 0:
#    print("O número é positivo.")
#elif numero <  0:
#    print("O número é negativo.")

#else:
    #print("O número é zero.")


# exemplo 2
#turno = input("Digite o turno que você estuda ('M', para manha, ou 'N', para noite): ").upper()

#if turno == 'M':
    #print("Bom dia!")
#else:
    #print("Boa noite!")   

#exemplo 3

# 1. CORREÇÃO: Converte a entrada para um número (float)
#try:
    #temperatura = float(input("Digite a temperatura de hoje: "))
#except ValueError:
   # print("Entrada inválida. Por favor, digite um número.")
   # exit()

# 2. CORREÇÃO: Usa elif para as condições de temperatura
#if temperatura > 30:
 #   print("It is extremely hot today.")
#elif temperatura < 10:
    # A ordem foi invertida para seguir a lógica (muito frio)
    #print("It is very cold today.")
#elif temperatura >= 10 and temperatura <= 30:
    # 3. CORREÇÃO: A lógica para clima moderado
    #print("The weather is cool today.")


    #xemplo 4
numero_par = int(input("Digite um número: "))

if numero_par > 10:
        print("Big number.")
elif numero_par <= 10:
        print("Small number.")
elif numero_par < 0:
        print("Numero impar.")        




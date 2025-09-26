#contador = 1

#while contador <=7:
    #print(contador)
    #contador = contador + 1



#for i in range (5, 0, -1):
    #print(i)


#tabuada

#x = 1 

#numero = int(input('Digite um número para ver a tabuada: '))

#while x <=10:
    #print(f'{numero} x {x} = {numero * x}')
    #x = x + 1


# loop com condição de parada

soma = 0
contador = 0

print("Digite números para somar. O programa para quando:")
print("- A soma ultrapassar 100, ou")
print("- Você digitar 0")
print()

while True:
    numero = float(input(f"Digite um número (soma atual: {soma}): "))
    
    if numero == 0:
        print("\nVocê digitou 0. Encerrando o programa.")
        break
    
    soma += numero
    contador += 1
    
    print(f"Número adicionado: {numero}")
    print(f"Nova soma: {soma}")
    
    if soma > 100:
        print("\nA soma ultrapassou 100! Encerrando o programa.")
        break
    
    print("-" * 30)

print(f"\nResumo:")
print(f"Números digitados: {contador}")
print(f"Soma final: {soma}")


#valor_a = 15
#valor_b = 15

#valor_a < valor_b  # False

#print(valor_a < valor_b)  # True


#palavra1 = "olá"
#palavra2 = "olá"

#palavra1 == palavra2

#print(palavra1 == palavra2)  # True


# cliente está cadastrado
cliente_cadastrado = True

# recebendo o valor da compra
total_compra = float(input("Digite o valor total da compra: "))

# condição booleana para frete grátis
frete_gratis = (total_compra > 200) and (cliente_cadastrado == True)

# exibindo o resultado (True ou False)
print(frete_gratis)

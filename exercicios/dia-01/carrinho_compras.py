#2 Shopping cart program

produto = input('Qual o produto você esta comprando?')
preco = float(input('Qual o preço do produto?'))
quantidade = int(input('Qual a quantidade do produto?'))

valor =  preco * quantidade

print(f'Você comprou {quantidade} produtos e valor final é: R$ {valor} reais.')

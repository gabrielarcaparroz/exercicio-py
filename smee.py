carro ={
    "marca": "Jeep",
    "modelo": "compass",
    "ano" : 2026
}

for chave in carro.keys():
    print(chave)

print('---------------------')

for chave, valor in carro.items():
    print(f'{chave}:{valor}')

#print(f'Cor: {carro["cor"]}')

cor = carro.get("cor", "não definido")
print(f'cor: {cor}')
print(f'Marca: {carro.get("marca", 'não definido')}')

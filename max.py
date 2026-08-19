pessoa = {
    "nome" : "Max",
    "idade" : 30,
    "cidade" : "São Paulo"
}

print(pessoa)

print(f'Nome: {pessoa["nome"]}')

pessoa["profissao"] = "Pogramador"
print(pessoa)

pessoa["idade"] = 31
print(f'Nome: {pessoa["nome"]}')

del pessoa["cidade"]
print(pessoa)
"""
Exercício - Sistema de Cadastro de Alunos com Dicionários

Desenvolva um programa em Python para criar um sistema simples
de cadastro e consulta de alunos, utilizando um dicionário
para armazenar as informações.

O programa deverá trabalhar com um dicionário no seguinte
formato

aluno = {
    "nome" : "Ana",
    "idade" : 18,
    "curso" : "Engenharia",
    "media" : 8.5
}

Requisitos:
O programa deverá:
1) Criar um dicionário contendo os dados de um ano: nome,idade, curso e media
2) Exibir todas as chaves do dicionário utilizando o método keys()
3) Exibir todos os valores utilizando o método values().
4) Exibir os dados completos utilizando o método items() - chave:valor
5) Solicitar ao usuário uma chave e utilizar get() para consulta
   - caso a chave exista, apresentar o valor corresponde
   - caso contrário, apresentar uma mensagem de erro
6) Solicitar ao usuário uma nova chave (turma) e valor para ser adicionado no dicionário
7) Solicitar ao usuário uma chave que deseja excluir - utilizar a função del
8) Ao final, exibir o dicionário atualiza

"""
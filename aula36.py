"""
Repetições
While (enquanto)
Executa uma ação enquando uma condição for verdadeira
Loop infinito -> quando um código não tem fim, ou seja, quando a condição nunca se torna falsa
"""

while condicao:
    nome = input('Qual o seu nome: ')
    print(f'Seu nome é {nome}')

    if nome == 'sair':
        break

print('Acabou')
class Pessoas:
    # método construtor, sempre será chamado independente de sua criação. 
    # ou seja, quando for criado uma instância o método construtor será chamado, com ou sem parâmetro
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

    # cria um método da classe
    def logar_sistema(self):
        print(f'{self.nome} está logado no sistema.\n')

# cria as instâncias de Pessoas
# 'Pedro', 63, 12345678900 são atributos dos parâmetros: nome, idade e cpf declarados no método construtor

p1 = Pessoas('Pedro', 63, 12345678900)

# exibe os atributos dos parâmetros da função def__init__(parâmetros) construtor da classe Pessoas:
print(f'\nExibe os atributos passados aos parâmetros:\nnome = {p1.nome}\nidade = {p1.idade}\ncpf = {p1.cpf}')


#  p1.logar_sistema() p1 chama a função logar_sistem da classe Pessoas, que exibe uma mensagem
print('\nmensagem da função logar_sistema:')
p1.logar_sistema()
class Pessoas:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf

    # cria um método da classe
    def logar_sistema(self):
        print(f'{self.nome} está logado no sistema.')

# cria as instâncias de Pessoas
p1 = Pessoas('Pedro', 63, 12345678900)

# cria outra pessoa
p2 = Pessoas('Paulo', 25, 11122233344)

# print(p1 ou p2 ou pns) - exibe o endereço da memoria de p1, p2, ns
print('\nEndereços de memória para p1 e p2:\n', p1)
print(p2,'\n')

# print(p1.nome) da instância p1 exibe o nome atribuído ao parâmetro nome na classe Pessoas
print('Nomes atribuídos a p1 e p2:\n', p1.nome)
print(p2.nome, '\n') # idem

#  p1.logar_sistema() p1 chama a função logar_sistem da classe Pessoas, que exibe uma mensagem
print('mensagem da função logar_sistema:')
p1.logar_sistema()
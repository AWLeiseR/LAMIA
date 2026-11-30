# Estrutura de definição de função
def saudacao():
  print('bom dia')

# def saudacao(nome):
#   print(f'bom dia {nome}')

# É possivel definir um valor padrão para os parametros
def saudacao(nome='Pessoa', idade=33):
  print(f'bom dia {nome}\nVc nem parece ter {idade} anos!')

# chamada da função
# Não existe imcompatibilidade com as funçoes pois ocorreu uma espécie de sobrecarga por uma ter parametro e a outra não
saudacao()
saudacao('Maria')
saudacao('João',33)
# Exemplo de passagem de valor para um parametro em especifico
# Isso só é possivel pois foi definido um valor padrão para os parametros
saudacao(idade=89)

# Aqui podemos criar uma espécie de funão main, só vai ser executada quando o arquivo for chamado diretamente
if __name__ =='__main__':
  print(__name__)
  saudacao('Ana', idade=30)

# Aqui é passado 3 parametros mas o retorno é um valor somente
def soma_e_multi(a, b, x):
  return a + b * x

# Além disso é possível reordenar os paramtros na chamada
a=soma_e_multi(x=10,a=2,b=3)
b=soma_e_multi(x=20,a=3,b=7)
resultado = a + b # os valores podem ser armazenados e usado para outras operações 
print(resultado) # Impressão do valor

# Passando tuplas por parametro

# def soma(*nums):
#   print(type(nums))

# A função abaixo é responsavel por varrer toda a tupla e retornar o total
# Com isso pode ser usada para diversas tuplas e não uma especifica
def soma(*nums):
  total = 0
  for n in nums:
    total += n
  return total

# todas as chamadas estão passando tuplas para a função
soma()
soma(1)
soma(1,2,3)
s = soma(1,2,3,4,5,6,7,8,9,10)
print (s)

# Exemplo de como passar um dicionario como parametro
# def resultado_final(**kwargs):
#   print(type(kwargs))
#   print(kwargs['nome'])
#   print(kwargs['nota'])
# print(resultado) # não vai ser impresso nada pois não existe retorno

def resultado_final(**kwargs):
 status = 'aprovado' if kwargs['nota'] >=7 else 'reprovado(a)'
 return status

# exemplo de como definir os parametros na chamada da função
resultado_final(a=10, b=3, c=2)
resultado = resultado_final(nome='Pedro', nota=7.3)
print(resultado)

# Programação funcional
def soma(a,b):
  return a + b
def sub(a,b):
  return a - b

# É possível atribuir uma função a uma variável e usar a variavel no lugar
somar = soma 
print(somar(3,4))

# Exemplo de declarar uma função que possui uma função por parametro
def operacao_binaria(fn, op1, op2):
  return fn(op1,op2)

# Como podemos chamar uma função que possui uma função como parametro
resultado = operacao_binaria(soma,13,48)
print(resultado)

# Outro exemplo pagora passando uma função de subtração
resultado = operacao_binaria(sub,13,48)
print(resultado)

"""
Exemplo de processamento parcial
onde uma função é declarada dentro da outra e retornada
usada quando se tem calculos que podem ser dividido em parte e que uma parte depende da outra
"""
def soma_parcial(a):
  # processamento pesado 1 - 10s
  # processamento pesado 2 - 10s
  # processamento pesado 3 - 40s
  def concluir_soma(b):
    return a + b # 10s
  return concluir_soma

# Aqui temos dois tipos de chamdas possíveis para o processamento parcial

# soma_total(1,2) -> 1m10s
# soma_total(1,3) -> 1m10s
# soma_total(1,4) -> 1m10s
soma_1 = soma_parcial(1) # 1m
r1 = soma_1(2)
r2 = soma_1(3)
r3 = soma_1(4)
# fn = soma_parcial(10)
# resultado = fn(12)

resultado = soma_parcial(10)(12)

print( resultado, r1, r2, r3)

# MAP
# o map cria uma nova lista não modificando a original
notas = [6.4, 7.2, 5.8, 8.4]

# Formas de fazer soma usando um método procedural
# for i, nota in enumerate(notas):
#   notas[i] = nota +1.5

# for i in range(len(notas)):
#   notas[i] = notas[i] +1.5

# Agora usando o map

def mais_um_meio(nota):
  return nota + 1.5

notas_finais = map(mais_um_meio, notas)
print(notas_finais)

# Outro exemplo desse uso é:
# dessa forma podemos deixar a função mais generica e passar a qtd que queremos somar a nota
def soma_nota(delta):
  def calc(nota):
    return nota + delta
  return calc

notas_finais_1 = map(soma_nota(1.5), notas)
notas_finais_2 = map(soma_nota(1.6), notas)
print(notas_finais_1)
print(notas_finais_2)

# REDUCE
# Essa função possui um acomulador e o elemento atual
# O método não esta disponivel por padrão, preciamos importar de uma biblioteca
from functools import reduce
# Essa maneira de fazer a soma evita que precisamos usar um for, o código fica muito mais simplificado e enxuto
total = reduce(somar, notas, 0)
print(total)

# Lambda
alunos = [
  {'nome':'Ana', 'nota':7.2},
  {'nome':'Breno', 'nota':8.1},
  {'nome':'Claudia', 'nota':8.7},
  {'nome':'Pedro', 'nota':6.4},
  {'nome':'Rafael', 'nota':6.7},
]
# a função lambda é uma função simples que é atribuida a uma variavel
# podemos compara-la as arrow functions no javascript
aluno_aprovado = lambda aluno: aluno['nota']>=7
# aluno_honra = lambda aluno: aluno['nota']>=9
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

# A função lambda é usada para filtrar todos os alunos aprovados, aqui é usado outra função built-in
alunos_aprovados = filter(aluno_aprovado, alunos)

# Utilizando uma função lambda para obter as notas e o map podemos fazer o print somente das ntoas dos alunos aprovados
notas_alunos_aprovados = map(obter_nota, alunos_aprovados)
total = reduce(somar, notas_alunos_aprovados, 0)

print(alunos)
print(notas_alunos_aprovados)
print(total/len(alunos_aprovados))

# Comprehension
# Existe uma sintaxe diferente que deixa o código menor e simples

# Vamos pegar como exemplo o filter do exemplo anterior
# alunos_aprovados = filter(aluno_aprovado, alunos)
# dentro do colchetes o formato segue da seguinte forma: o que você quer pegar e depois o loop em cima dos elementos
# é possível colocar após o loop colocar um teste para filtrar a lista que possui
alunos_aprovados = [aluno['nota'] for aluno in alunos if aluno['nota'] >= 7]

# Agora vamos pegar as notas, substituindo o map por essa sintaxe
# notas_alunos_aprovados = map(obter_nota, alunos_aprovados)
notas_alunos_aprovados = [aluno['nota'] for aluno in alunos_aprovados]

# Orientação a Objetos

# Estrutura de uma classe simples
class Produto:
  pass

# Como instanciar uma classe:
p1 = Produto()
p2 = Produto()

# Agora podemos passar atributos para a instancia através do seu construtor
class Produto:
  def __init__(self, nome, preco = 1.99,desc=0):
    self.nome = nome
    self.preco = preco
    self.desc = desc

# É possível criar metodos dentro de uma classe
  # def preco_final(self):
  #   return (1 - self.desc) * self.preco
# Dessa forma transformamos o método em uma espécie de um atributo não precisando chamar como se fosse um método
  @property  
  def preco_final(self):
    return (1 - self.desc) * self.preco


# Como instanciar uma classe:
p1 = Produto('Caneta')
p2 = Produto('Caderno', 12.99, 0.2)
 
# As propriedades são acessiveis atraves do formato instancia.atributo ou método

# Caso o método não fosse uma property, seria chamado assim 
# print(p1.nome, p1.preco, p1.desc, p1.preco_final())
print(p1.nome, p1.preco, p1.desc, p1.preco_final)
print(p2.nome, p2.preco, p2.desc,  p2.preco_final)

# Outra alternativa é criar propriedades "privadas"
# Elas ainda podem ser acessíveis mas é mais verboso
class Produto:
  def __init__(self, nome, preco = 1.99,desc=0):
    # Para transformar o atribruto em privado usamos o underline na frente do nome da variavel
    self.nome = nome
    self.__preco = preco
    self.desc = desc
# Ao transformar a propriedade em privada é preciso criar método para acessar a propriedade
# Isso é usado quando é preciso controlar quando ou quem tem acesso ou poder de alterar o valor
# Getter  
  @property
  def preco(self):
    return self.__preco
# setter
  @preco.setter
  def preco(self, novo_preco):
    if(novo_preco>0):
      self.__preco = novo_preco

  @property  
  def preco_final(self):
    return (1 - self.desc) * self.preco

# Heranças

class Carro:
  def __init__(self):
    self.__velocidade = 0

  @property
  def velocidade(self):
    return self.__velocidade

  def acelerar(self):
    self.__velocidade += 5
    return self.__velocidade
  
  def frear(self):
    self.__velocidade -= 5
    return self.__velocidade
  
# Para definirmos herança de classe basta passar o nome da classe como "parametro"
# Dessa forma tem acesso a todos os métodos/propriedade que a classe anterior possui
class Uno(Carro):
  pass
 
# Podemos sobrescrever métodos que ja existem nesse caso o carro acelera duas vezes mais que a class carro
class Ferrari(Carro):
  def acelerar(self):
      super().acelerar()
      return super().acelerar()
  pass


# Membros de classe
class Contador:
  contador = 0 # Dessa forma deifinimos um atributo de classe (não precisa ser instanciado para acessar)
 
 # Método de instância, precisa de um objeto para ser chamado
  def inst(self):
     return 'Estou bem!'

  # Método de instância que muda o contador só desse objeto
  def inc_maluco(self):
    self.contador += 1
    return self.contador
  
  @classmethod
  def inc(cls):
    cls.contador +=1
    return cls.contador

  @classmethod
  def dec(cls):
    cls.contador -= 1
    return cls.contador
# Dessa forma que implementamos um método estático, ele não recebe como parametro o self ou cls
  @staticmethod
  def mais_um(n):
    return n + 1

# Dessa forma nao precisamos instanciar para ter acesso aos metodos e atributos 
print(Contador.inc())
print(Contador.dec())
print(Contador.mais_um(99))

c1 = Contador()
print(c1.inst())

# inc_maluco cria um contador próprio no objeto, o da classe não muda
print(c1.inc_maluco())
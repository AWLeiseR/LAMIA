#!python3

print('Bem vindo!') #comando inicial de impressão no terminal

print(__name__) #imprime o nome do módulo (pode ser o caminho pacote.sub.arquivo por exemplo)
print(__package__) #imprime o nome do package (pode ser o caminho pacote.sub. por exemplo)

print(abs(-333)) #exemplo de função built-in (esta sempre disponível no python)

# exemplo de declaração de variaveis
a = 1

b = 3.4

print(a + b)

"""
exemplo de comentário com mais de 
1 linha
"""

texto = 'Sua idade é ...'
idade = 23

print(texto + str(idade)) # exemplo de concatenação simples de texto com outra variáveis

print(f'{texto} {12+13}') # Exemplo de interpolação de valores
print(f'{texto} {idade}') # Exemplo de interpolação de valores

print(3*'Bom dia') # Exemplo de operação em cima de uma string

saudacao = 'Bom dia' 
print(3*saudacao) # Exemplo de operação em cima de uma string com uma variavel

PI = 3.14 # Convenção de declaração de uma constante, sempre em letras maiúsculas

raio = float(input('Informe o raio da circ?')) # Exemplo de como fazer um input do teclado e usar o valor em calculo

# area = PI * raio * raio
area = PI * pow(raio,2) # Exemplo de outra função built-in para potenciação

print(f'A área da circ é {area} m2')

# Tipos básico da linguagem Python

print(type(1)) # int
print(type(1.1)) # float
print(type('texto')) # string
print(type(True)) # boolean
print(type(False)) # boolean

# listas

nums = [1,2,3] # Exemplo de declaração de uma lista sempre com [] separado por vírgula

print(type(nums))

nums.append(3) # Adição de um  elemento ao final da lista, lista aceita elementos repetidos

print(len(nums)) # Len, função que retorna o tamanho da lista

nums[3] = 100 # Exemplo de como acessar e alterar um elemento específico da lista

nums.insert(0, 100) # Exemplo de como inserir um item em uma posição específica

print(nums[-1]) # exemplo deo com acessar o último item
print(nums[-2]) # exemplo doe com acessar o penultimo item

# Tuplas

nomes = ( 'Ana', 'Bia', 'Gui', 'Ana') # Declaração de uma Tupla, sempre usando () e separada por virgula. Também aceita repetições

print('bia' in nomes) # Exemplo de busca rápida em uma tupla, serve para a lista também, retorna um bool (true or false)

print(nomes[1:2]) # Exemplo de como selecionar um intervalo de valores da tupla (ou listas também)
print(nomes[1:-1]) # Exemplo de como selecionar um intervalo de valores o penultimo
print(nomes[1:-1]) # Exemplo de como selecionar um intervalo de valores o ante-penultimo
print(nomes[1:]) # Exemplo de como selecionar todos elementos até o final
print(nomes[:-2]) # Exemplo de como selecionar todos elementos do inicio até o penultimo 

# diferença entre string e tupla pode ser uma vírgula
print(type(('bia')))
print(type(('bia',)))

# Conjuntos

print({1,2,3}) # Conjunto declaração/impressão de um conjunto 
print({1,2,3,3,3,3,3}) # Conjunto não aceita elementos repetidos

conj = {1,2,3,3,3,3,3}
print(conj[3]) # Conjunto não é um elemento indexado

# Dicionários
# É semelhante a um objeto do javascript constituido por chave e valor

aluno = {
  'nome': 'Pedro Henrique',
  'nota': 9.2,
  'ativo': True
}

print(type(aluno))
# Exemplo de como acessar propriedades do dicionário
print(aluno['nome'])
print(aluno['nota'])
print(aluno['ativo'])

# Operadores unarios

print(not False) # Op 'not' inverte o valor boolean
print(not True) # Op 'not' inverte o valor boolean
print(--3) # não existe operador de decremento ou incremento mas inverte o sinal do numero (de menos vai apra mais)

# Operadores Aritméticos

x = 10
y = 3

# +3 operador prefix
# 3++ operador posfix
# 3+4 operador infix

print(x + y) # Soma
print(x - y) # Subtração
print(x * y) # Multiplicação
print(x / y) # Divisão
print(x % y) # Módulo

# Módulo (par/impar)

par = 32
impar = 33
# Através do modulo (resto da divisão) é possível saber se um numero é par ou impar
print(par % 2 == 0)
print(impar % 2 == 1)

# Operadores Relacionais

x = 7
y = 5

print(x > y) # Operador maior
print(x >= y) # Operador maior igual
print(x < y) # Operador menor
print(x <= y) # Operador menor igual
print(x == y) # Operador de igualdade
print(x != y) # Operador desigualdade

# Atribuição 
# Python possui a tipagem dinamica, a mesma variável podendo ter diferente tipo de dado ao decorrer do programa
resultado = 2
print(resultado)

resultado = ''
print(resultado)

resultado = 3
# Operação em cima do próprio valor 
resultado += resultado # Exemplo resultado = resultado + resultado 
resultado += 3 # Exemplo resultado = resultado + 3
resultado -= 3 # Exemplo resultado = resultado - 3
resultado *= 3 # Exemplo resultado = resultado * 3
resultado /= 3 # Exemplo resultado = resultado / 3
resultado %= 3 # Exemplo resultado = resultado % 3

print(resultado)

# Operadores Lógicos

b1 = True
b2 = False
b3 = True

print(b1 and b2 and b3) # and -> todos precisam ser verdadeiros para o resultado ser verdadeiro
print(b1 or b2 or b3) # and -> somente um precisa ser verdadeiros para o resultado ser verdadeiro
print( b1 != b2) # exemplo de xor ^

print(b1 and not b2 and b3) # Exemplo de uso dos operadores not e and

print(b1 and not b2 and x < y) # Exemplo de combinação de operadores lógicos e relacionais

# Operador Ternário

lockdown = True
grana = 30

# Uso de um operador para uma verificação rápida, 
# primeiro valor é caso condição for verdadeiro e segundo caso condição for falso
status = 'Em casa' if lockdown and grana <= 100 else 'Uhuu' 

# Estrutura IF

nota = float(input('Informe a nota do aluno: '))
comportado = True if input('Comportado (s/n): ') == 's' else False

# Exemplo de estrutura para testar um valor e retornar diferentes resultados dependendo da condição
if nota >=9 and comportado:
  print('Duas palavras: para bens! :P')
  print('Quadro de honra')
elif nota >= 7:
  print('Aprovado')
elif nota >= 5.5:
  print('Recuperação')
elif nota >= 3.5:
  print('Recuperação + Trabalho')
else:
  print('Reprovado')

print(nota)

# Estrutura IF part 2

a = 'valor' # True
a = 0 # False, apesar de ser um valor mas o 0 é considerado falso ao contrario do 1 que é sempre verdadeiro
a = -0.0001 # True
a = ' ' # True
# Todas opções abaixo são vazias por isso false
a = '' # False
a = [] # False
a = {} # False

# compara um valor para ver se tem um valor ou expressão que é convertido em T ou F
if a:
  print("existe!!!")
else:
  print("não existe ou zero ou vazio...")

# For

# Executa código várias vezes, no caso de 0 até 9
for i in range(10):
  print(i)

# Os paramteros de range são valor inicial, valor final e o passo/incremento
for i in range(1, 100, 7):
  print(i)

# É possivel fazer com decremento também
for i in range(20, 0, -3):
  print(i)

nums = [2, 4, 6, 8]

# Percore todos os elementos da lista
for n in nums:
  # Segundo parametro de print é o end por default é o \n mas é possível alterar para que fique todos os prints em uma linha só
  print(n, end=" ")

texto = 'Python é muito massa!'
# O mesmo é possivel com strings, o for percorre caracter por caracter
for letra in texto:
  print(letra, end=' ')

# O range também funciona com conjuntos
for n in {1, 2, 3, 4, 4, 4}:
  print(n, end=' ')

produto = {
  'nome': 'Caneta',
  'preco': 8.80,
  'desc': 0.5
}
# É possível fazer o for em um dicionário, ele vai varrer todas as chaves existente 
for atrib in produto:
  print(atrib, '==>', produto(atrib))
# Outra forma de fazer a mesma coisa, agora acessando diretamente as items
for atrib, valor in produto.items():
  print(atrib, '==>', valor)

# Outra forma de fazer a mesma coisa, agora acessando diretamente as valores
for valor in produto.values():
  print(valor, end=' ')

# Outra forma de fazer a mesma coisa, agora acessando diretamente as valores
for atrib in produto.keys():
  print(atrib, end=' ')

# While

x = 10
# O while serve como um loop que não possue o número de execuções pré-determinado
while x != -1:
  x = float(input('Informe o número ou -1 para siar:'))

total = 0
qtde = 0
nota = 0

while nota != -1:
  nota = float(input('Informe a nota ou -1 para sair: '))
  if nota != -1:
    qtde += 1
    total +=nota

print(f'A média da turma é {total/qtde}')

# É possível usar ele com repetições determinadas 
# Determinação da variavel
x= 10
# quando for zero ele vai parar
while x:
  print(x)
  # forma de decremento para chegar no zero
  x-=1
print('Fim')

# Outros exemplos de laços

pessoas = [ 'Gui', "Rebeca"]
adjs = ['Sapeca', 'inteligente']

for p in pessoas:
  for a in adjs:
    print(f'{p} é {a}')

# quando se tem loops vazios precisamos usar o pass para não dar erro
for i in [1,2,3]:
  pass

# existe também o valor continue, que não para o loop, mas interrompe aquela execução
for i in range(1, 11):
  if i % 2 == 1:
    continue
  print(i)
# O valor break interrompe todo o loop
for i in range(1, 11):
  if i==5:
    break
  print(i)

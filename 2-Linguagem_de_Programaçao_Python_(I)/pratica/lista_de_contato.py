# Declaração da classe de contatos
class Contato:
  # inicialização/contructor da classe
  def __init__(self, nome, telefone ):
    self.nome = nome
    self.__telefone = telefone # atributo/propriedade privada
    self.favorito = False
    self.chamadas = 0
    self.historico_chamadas = []

  @property
  def telefone(self): # getter do atributo telefone
    return self.__telefone

  @telefone.setter
  def telefone(self,value): # setter do atributo telefone
    if(len(value)<9):
      print('telefone invalido')
      return
    self.__telefone = value
  
  def registrar_chamada(self, duracao_seg, tipo="voz"): #função para registrar a chamada realizada
    self.chamadas += 1
    self.historico_chamadas.append((self.chamadas, tipo, duracao_seg))
  
  @property
  def categoria(self): # função que retorna a categoria usando o decorator @property, transforamdno a função em algo analogo a uma propriedade
    return "VIP" if (self.chamadas >= 10 or self.favorito) else "Padrão"
  


if __name__ == '__main__':
  # declaração e instaciação de variaveis e objetos
  ddd = set()
  relatorio_categorias = {"VIP":0,"Padrão":0}
  c1 = Contato('Roberto', '43999999999')
  c2 = Contato('Bob', '44998989898')
  c3 = Contato('Beatriz', '47998989898')
  c4 = Contato('Barbara', '44998989898')
  agenda = []
  agenda.append(c1)
  agenda.append(c2)
  agenda.append(c3)
  agenda.insert(0,c4)

 # registro de chamadas
  c1.registrar_chamada(10)
  c1.registrar_chamada(60)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)
  c2.registrar_chamada(120)

  # função para extração do ddd dos telefones
  def extrair_ddd(str):
      return str[:2]

  # Loop para extrair os ddds e colocar em uma conjunto que não aceita valores repretidos
  for item in agenda:
    ddd.add(extrair_ddd(item.telefone))

  # loop para contabilizar os numeros por categoria
  for item in agenda:
    cat = item.categoria
    relatorio_categorias[cat] += 1

  # impressão dos dados
  print('---- Relatorios ----')
  for item, valor in relatorio_categorias.items():
    print(item, ':', valor)

  print(' ---- DDDs distintos dos contatos ---- ')
  for item in ddd:
    print(item, end=' ')

  print('\n ---- Contatos da agenda ---- ')

  for contato in agenda:
    print(f"Contato: {contato.nome} | Telefone: {contato.telefone} | Chamadas: {contato.chamadas} | Categoria: {contato.categoria}")

  print('\n ---- Busca Interativa ---- ')
  while True:
    busca = input('Digite um nome para buscar (ou "sair"): ')

    if busca == 'sair':
      break
    
    if not busca:
      print('nenhuma buca inserida')
      continue

    encontrado = False
    for contato in agenda:
      if busca == contato.nome:  
        encontrado = True
        print(f'Encontrado: {contato.nome} | Tel: {contato.telefone} | Categoria: {contato.categoria} | Favorito: {contato.favorito}')
        if not contato.favorito:
          fav = input('Deseja favoritar? s/n: ')
          contato.favorito = True if fav == 's' else False
        break

    if not encontrado:
      print('Contato não encontrado.')
from functools import reduce

class Contato:
  def __init__(self, nome, telefone ):
    self.nome = nome
    self.__telefone = telefone
    self.favorito = False
    self.chamadas = 0
    self.historico_chamadas = []

  @property
  def telefone(self):
    return self.__telefone

  @telefone.setter
  def telefone(self,value):
    if(len(value)<9):
      print('telefone invalido')
      return
    self.__telefone = value
  
  def registrar_chamada(self, duracao_seg, tipo="voz"):
    self.chamadas += 1
    self.historico_chamadas.append((self.chamadas, tipo, duracao_seg))
  
  @property
  def categoria(self):
    return "VIP" if (self.chamadas >= 10 or self.favorito) else "Padrão"
  


if __name__ == '__main__':
  ORIGEM = ("celular", "trabalho", "casa")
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


def extrair_ddd(str):
    return str[:2]

for item in agenda:
  ddd.add(extrair_ddd(item.telefone))


for item in agenda:
  cat = item.categoria
  relatorio_categorias[cat] += 1

print('---- Relatorios ----')
for item, valor in relatorio_categorias.items():
  print(item, ':', valor)

print(' ---- DDDs distintos dos contatos ---- ')
for item in ddd:
  print(item, end=' ')

print('\n ---- Contatos da agenda ---- ')

for contato in agenda:
  print(f"Contato: {contato.nome} | Telefone: {contato.telefone} | Chamadas: {contato.chamadas} | Categoria: {contato.categoria}")
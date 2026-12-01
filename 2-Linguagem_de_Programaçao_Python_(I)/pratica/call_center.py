from functools import reduce
# Classe das linhas telefonicas de atendimento
class LinhaAtendimento:
  total_linhas = 0

  def __init__(self, numero_linha):
    self.numero_linha = numero_linha
    self.__ocupada = False
    self.__chamadas_atendidas = 0
    self.__duracao_total = 0
    LinhaAtendimento.total_linhas += 1

  @property
  def ocupada(self): # getter do status da linha
    return self.__ocupada

  @property
  def duracao_total(self): # getter dos segundos que a linha passou em atendimento
    return self.__duracao_total
  
  def atender(self): # método que muda o estado da linha para ocupado
    self.__ocupada = True
  
  def encerrar(self, duracao=0): # método que encerra a ligação e contabiliza o tempo
    self.__ocupada = False
    self.__duracao_total += duracao
    self.__chamadas_atendidas += 1
  
  @property
  def chamadas_atendidas(self): # getter para o total de chamadas atendidas
    return self.__chamadas_atendidas
  
  @classmethod
  def get_total_linhas(cls): # método de classe para retornar o calor de linhas instanciadas
    return cls.total_linhas
  
  @staticmethod
  def normalizar_telefone(tel): # método statico para normalização de numeros de telefones
    return tel.replace('-','').replace(' ','').replace('(','').replace(')','')

  def registrar_lote_atendimento(self, *duracoes): # método para fazer o registro de vários atendimentos mediante os segundos
    for duracao in duracoes:
      self.atender()
      self.encerrar(duracao)

# Classes que Herdam a linha de atendimento      
class LinhaComercial(LinhaAtendimento):
  def __init__(self, numero_linha):
    super().__init__(numero_linha)
    self.setor = 'Vendas'

class LinhaEmergencia(LinhaAtendimento):
  def __init__(self,numero_linha, servico='SAMU'):
    super().__init__(numero_linha)
    self.setor = 'Emergencia'
    self.servico = servico
    self.fichas_ocorrencias = []
  
  def criar_ficha_ocorrencia(self, **detalhes): # método para criar um historico de atendimento com as informações do atendido 
    self.fichas_ocorrencias.append(
      detalhes
    )
    

if __name__ == '__main__':
  # instancias de linha de atendimento e suas subclasses
  call_center_1 = LinhaAtendimento('333333333')
  call_center_2 = LinhaEmergencia('192')  
  call_center_3 = LinhaEmergencia('193', "bombeiros")  
  call_center_4 = LinhaComercial('0800-123')
  #  Lista de linhas instanciadas
  central= [call_center_1, call_center_2, call_center_3, call_center_4] 

  # chamada de método statico
  print(LinhaEmergencia.normalizar_telefone('43 4444-4444'))

  # registro de atendimentos
  call_center_1.registrar_lote_atendimento(32,1,23,20)
  call_center_2.registrar_lote_atendimento(32,1,23,20,100,30)
  call_center_3.registrar_lote_atendimento(32,1,23,20,10)
  call_center_4.registrar_lote_atendimento(32,1,23)
  # criação de ficha de ocorrencia para a linha de emergencia
  call_center_2.criar_ficha_ocorrencia(protocolo='20206-11-30',nome='Roberto',prioridade='Alta' )
  
  print('--Dados--')

# impressão do numero total de linhas instânciadas
  print('total linhas telefonica: ',LinhaAtendimento.get_total_linhas())
  for linha in central:
    print(f'numero: {linha.numero_linha}, status: {linha.ocupada}, chamadas atendidas: {linha.chamadas_atendidas}, duracao total {linha.duracao_total} segundos')
    if type(linha)==LinhaEmergencia:
      print('fichas de ocorrencia',linha.fichas_ocorrencias)

  print('---Relatorios---')
  # criação de função lambda para verificar se o minimo de ligações foi efetudado
  atendeu = lambda linha, minimo: linha.chamadas_atendidas > minimo
  # Uso de função como retorno
  def filtro_min_chamadas(minimo):
    def verificar(linha):
      return atendeu(linha,minimo)    
    return verificar
  # Chamada de função como retorno
  meta = filtro_min_chamadas(5)
  # Filtro das linhas que alcançaram a meta
  linhas_filtradas = list(filter(meta, central))
  # criação da lista somente com os numeros das linhas que alcançaram a meta
  numeros = list(map(lambda linha: linha.numero_linha, linhas_filtradas))
  print('Linhas que passaram a meta:',numeros)
  # Uso do reduce para calcular o tempo total de atendimento
  def somar(a,linha):
    return a + linha.duracao_total
  total_duracao = reduce(somar, central, 0)
  print('total de tempo das chamadas:',total_duracao,'segundos')
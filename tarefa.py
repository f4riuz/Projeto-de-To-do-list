from datetime import datetime

class Tarefa:
    def __init__(self, titulo, descricao, data_vencimento, status='Pendente'):
        self.titulo = titulo
        self.descricao = descricao
        self.data_vencimento = datetime.strptime(data_vencimento, '%d/%m/%Y')
        self.status = status

    def __repr__(self):
        return f'\nTarefa: {self.titulo} | Descricao: {self.descricao} | Data Vencimento: {datetime.strftime(self.data_vencimento, '%d/%m/%Y')} | Status: {self.status}.'

    def editar_titulo(self, titulo):
        self.titulo = titulo

    def editar_descricao(self, descricao):
        self.descricao = descricao

    def editar_data_vencimento(self, data_vencimento):
        self.data_vencimento = datetime.strftime(data_vencimento, '%d/%m/Y')

    def esta_atrasada(self, data_vencimento):
        return datetime.now() > data_vencimento and self.status == 'Pendente'

    def marcar_concluida(self):
        self.status = 'Concluida'

    def detalhes(self):
        print(f'\nTarefa: {self.titulo}\nDescricao: {self.descricao}\nData Vencimento: {datetime.strftime(self.data_vencimento, '%d/%m/%Y')}\nStatus: {self.status}')
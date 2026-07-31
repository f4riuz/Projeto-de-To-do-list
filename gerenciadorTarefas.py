from persistencia import carregar_tarefa, salvar_tarefa
from tarefa import Tarefa
from os import system as cmd

class task_manager:
    def __init__(self, nome_arquivo='Tarefas.pkl'):
        self.nome_arquivo = nome_arquivo
        self.tarefas = carregar_tarefa(nome_arquivo)

    def criar_tarefa(self, titulo, descricao, data_vencimento):
        tarefa = Tarefa(titulo, descricao, data_vencimento)
        self.tarefas.append(tarefa)
        print(f'\n{tarefa} \nCriada com sucesso.')

    def listar_tarefas(self, status=None):
        if not self.tarefas:
            print('Nenhuma tarefa encontrada.')
            return

        for i, tarefa in enumerate(self.tarefas):
            if status is None or tarefa.status == status:
                print(f"\nTarefa {i+1}:\n{tarefa.detalhes()}")
        print('Fim da lista de tarefas.')

    def editar_tarefa(self, indice, titulo=None, descricao=None, data_vencimento=None):
        if 0 <= indice < len(self.tarefas):
            tarefa = self.tarefas[indice]
            if titulo:
                tarefa.editar_titulo(titulo)
            if descricao:
                tarefa.editar_descricao(descricao)
            if data_vencimento:
                tarefa.editar_data_vencimento(data_vencimento)

            print(f'\nTarefa: {tarefa}\n editada com sucesso.')



        



gerenciador = task_manager()
gerenciador.criar_tarefa('Limpar bumbum', 'Com papel higienico', '20/08/2026')
gerenciador.criar_tarefa('Cagar no chao', 'limpar com pano e joga o pano fora', '20/08/2026')
cmd('cls')
gerenciador.listar_tarefas()
#print()
import pickle

def salvar_tarefa(tarefas, nome_arquivo='Tarefas.pkl'):
    with open(nome_arquivo, 'wb') as arquivo:
        pickle.dump(tarefas, arquivo)
        print(f"\nTarefa salva com sucesso no arquivo: '{nome_arquivo}'.")

def carregar_tarefa(nome_arquivo='Tarefas.pkl'):
    try:
        with open(nome_arquivo, 'rb') as arquivo:
            pickle.load(arquivo)
            print(f"\nArquivo: '{nome_arquivo}' Carregado com sucesso.")
    except FileNotFoundError:
        print(f"\nArquivo: '{nome_arquivo}' Nao existe.")
        return []
    except EOFError:
        print(f"\nArquivo: '{nome_arquivo}' Esta vazio.")
        return []
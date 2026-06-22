import os
import shutil
import time

def existencia_pastas():
    ### Verificar se as pastas existem, caso contrário, criar as pastas
    pastas = ['Documentos', 'PDF', 'Imagens', 'Videos', 'Audios', 'Programas', 'Outros']
    for pasta in pastas:
        if not os.path.exists(os.path.join(downloads, pasta)):
            os.makedirs(os.path.join(downloads, pasta))

def mover_arquivos():
    ### Mover os arquivos para as pastas correspondentes
    for item in os.listdir(downloads):
        item_path = os.path.join(downloads, item)
        if os.path.isfile(item_path):
            if item.endswith(('.docx', '.txt')):
                shutil.move(item_path, os.path.join(downloads, 'Documentos', item))
            elif item.endswith('.pdf'):
                shutil.move(item_path, os.path.join(downloads, 'PDF', item))
            elif item.endswith(('.jpg', '.jpeg', '.png', '.gif')):
                shutil.move(item_path, os.path.join(downloads, 'Imagens', item))
            elif item.endswith(('.mp4', '.avi', '.mkv')):
                shutil.move(item_path, os.path.join(downloads, 'Videos', item))
            elif item.endswith(('.mp3', '.wav', '.ogg')):
                shutil.move(item_path, os.path.join(downloads, 'Audios', item))
            elif item.endswith(('.exe', '.msi')):
                shutil.move(item_path, os.path.join(downloads, 'Programas', item))
            else:
                shutil.move(item_path, os.path.join(downloads, 'Outros', item))

def remover_pastas_vazias():
    ### Remover pastas vazias
    pastas = ['Documentos', 'PDF', 'Imagens', 'Videos', 'Audios', 'Programas', 'Outros']
    for pasta in pastas:
        pasta_path = os.path.join(downloads, pasta)
        if os.path.exists(pasta_path) and not os.listdir(pasta_path):
            os.rmdir(pasta_path)

def remover_arquivos_antigos(dias, simular=True):
    ### Remover arquivos antigos
    agora = time.time()
    limite = dias * 24 * 60 * 60

    for item in os.listdir(downloads):
        item_path = os.path.join(downloads, item)
        if os.path.isfile(item_path):
            if os.path.isfile(item_path):
                idade = agora - os.path.getmtime(item_path)
                if idade > limite:
                    if simular:
                        print(f"Simulando remoção do arquivo: {item}")
                    else:
                        os.remove(item_path)

downloads = os.path.join(os.path.expanduser("~"), "Downloads")

Menu = """
1. Organizar arquivos
2. Remover arquivos antigos
3. Sair
"""
while True:
    print(Menu)
    escolha = input("Escolha uma opção: ")

    if escolha == '1':
        existencia_pastas()
        mover_arquivos()
        remover_pastas_vazias()
        print("Arquivos organizados com sucesso!")
    elif escolha == '2':
        dias = int(input("Digite o número de dias para considerar um arquivo como antigo: "))
        simular = input("Deseja simular a remoção dos arquivos? (s/n): ").lower() == 's'
        remover_arquivos_antigos(dias, simular)
        print("Processo de remoção concluído!")
    elif escolha == '3':
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Por favor, tente novamente.")
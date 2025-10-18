from pathlib import Path
import shutil as Shutil
from winotify import Notification, audio

# Pasta Para monitorar
pastaDestino = Path("C:/Users/Kiko/Downloads")

extensoes = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv", ".wmv"],
    "Musicas":[".mp3",".wav",".flac",".aac",".ogg",".wma"],
    "Documentos": [".pdf", ".docx", ".doc", ".xlsx",".txt", ".pptx"],
    "Instaladores": [".exe", ".msi", ".deb", ".rpm"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"]
}

# Dicionário para contar arquivos por categoria
contador_categoria = {categoria: 0 for categoria in extensoes}
contador_categoria["Outros"] = 0  # adiciona categoria "Outros"

# Percorre todos os itens da pasta
for item in pastaDestino.iterdir():
    # Verifica se é arquivo, se não, ira ignorar
    if not item.is_file():
        continue  

    tipo = item.suffix.lower()
    encontrado = False

    for categoria, lista in extensoes.items():
        if tipo in lista:                                # "/" do pathlib constrói caminhos
            destino_path = pastaDestino / categoria      # Cria o caminho da pasta
            destino_path.mkdir(exist_ok=True)            # Garante que a pasta existe
            Shutil.move(item, destino_path / item.name)  # Move o arquivo
            contador_categoria[categoria] += 1           
            encontrado = True
            break

    if not encontrado:
        destino_path = pastaDestino / "Outros"
        destino_path.mkdir(exist_ok=True)
        Shutil.move(item, destino_path / item.name)
        contador_categoria["Outros"] += 1                 


# mensagem notificação
mensagem = "\n".join([f"{cat}: {qtde}" for cat, qtde in contador_categoria.items() if qtde > 0])

toast = Notification(app_id="Organizador Downloads",
                     title="Organização concluída!\n",
                     msg=f"{mensagem}",
                     duration="short")

toast.set_audio(audio.Default, loop=False)  
toast.show()
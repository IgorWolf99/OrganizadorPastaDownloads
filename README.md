# 📂 Organizador de Downloads

Um script em Python que mantém a sua pasta **Downloads** organizada automaticamente, movendo arquivos para pastas específicas de acordo com o tipo.

---

## Funcionalidades

- Organiza arquivos em categorias:

| Categoria        | Extensões Principais               | Ícone |
|-----------------|----------------------------------|-------|
| Imagens          | `.png`, `.jpg`, `.jpeg`, `.gif`  | 🖼️     |
| Vídeos           | `.mp4`, `.avi`, `.mov`, `.mkv`   | 🎬     |
| Músicas          | `.mp3`, `.wav`, `.flac`          | 🎵     |
| Documentos       | `.pdf`, `.docx`, `.txt`, `.xlsx` | 📄     |
| Instaladores     | `.exe`, `.msi`, `.deb`, `.rpm`   | 💾     |
| Compactados      | `.zip`, `.rar`, `.7z`, `.tar`    | 🗜️     |
| Outros           | Qualquer outro arquivo            | ❓     |

- Notificação do Windows antes da organização.
- Mantém a pasta Downloads limpa sem esforço manual.

---

##  Requisitos

- Python 3.8+  
- Bibliotecas Python:
  - `pathlib` (nativa)
  - `shutil` (nativa)
  - `win10toast` (para notificações)

##  Agendamento Automático

Para rodar o script automaticamente todos os dias:

 - Abra o Agendador de Tarefas do Windows.

 - Crie uma nova tarefa:

 - Disparador: Diário às 19h.

 - Ação: Executar pythonw.exe do seu ambiente virtual com o script organizador.py.

 - Salve a tarefa. O script será executado em segundo plano sem abrir terminal.

  <img width="399" height="254" alt="image" src="https://github.com/user-attachments/assets/50a88786-3ef6-4c3e-a2de-95f5804da59c" />
  <img width="808" height="607" alt="image" src="https://github.com/user-attachments/assets/38abd159-387b-4057-a858-bc369f072788" />


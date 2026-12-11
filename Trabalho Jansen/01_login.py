# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image
from menu import abrir_menu

EMAIL = "senai@senai.com.br"
SENHA = "123"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def valida_login():
    email_digitado = email.get().strip().lower()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        status_login.configure(text="Login efetuado com sucesso!", text_color="green", font=("Roboto", 15, "bold"))
        janela_login.after(500, lambda: abrir_menu(janela_login))
    else:
        status_login.configure(text="Login e/ou senha incorretos!", text_color="red", font=("Roboto", 15, "bold"))


janela_login = ctk.CTk()
janela_login.geometry("400x550")
janela_login.resizable(False, False)
janela_login.title("Login do Sistema")

titulo = ctk.CTkLabel(janela_login, text="Bem vindo ao Sistema!", font=("Roboto", 21, "bold"))
titulo.pack(pady=40)

imagem_login = ctk.CTkImage(dark_image=Image.open("icon_ctfrete.png"), size=(250, 130))
visualizar_login = ctk.CTkLabel(janela_login, image=imagem_login, text="")
visualizar_login.pack(pady=10)

email = ctk.CTkEntry(janela_login, placeholder_text="Digite seu email", width=300, height=40)
email.pack(pady=10)

senha = ctk.CTkEntry(janela_login, placeholder_text="Digite sua senha", show="*", width=300, height=40)
senha.pack(pady=10)

botao_login = ctk.CTkButton(
    janela_login,
    text="ACESSAR",
    font=("Roboto", 15, "bold"),
    width=300,
    height=50,
    hover_color="#000000",
    command=valida_login
)
botao_login.pack(pady=20)

status_login = ctk.CTkLabel(janela_login, text="")
status_login.pack(pady=10)

janela_login.mainloop()

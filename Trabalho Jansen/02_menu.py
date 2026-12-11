# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image
from calculadora import abrir_calculadora
from frete import abrir_cotacao_frete


def abrir_menu(janela_login):
    janela_login.withdraw()

    janela_menu = ctk.CTkToplevel(janela_login)
    janela_menu.geometry("400x550")
    janela_menu.resizable(False, False)
    janela_menu.title("Menu do Sistema")
    janela_menu.protocol("WM_DELETE_WINDOW", janela_login.destroy)

    imagem_menu = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))
    visualizar_menu = ctk.CTkLabel(janela_menu, image=imagem_menu, text="")
    visualizar_menu.pack(pady=10)

    titulo_menu = ctk.CTkLabel(janela_menu, text="Menu", font=("Roboto", 35, "bold"))
    titulo_menu.pack(pady=5)

    botao_calc = ctk.CTkButton(
        janela_menu,
        text="Calculadora",
        font=("Roboto", 15, "bold"),
        width=300,
        height=60,
        hover_color="#4876FF",
        command=lambda: abrir_calculadora(janela_menu)
    )
    botao_calc.pack(pady=5)

    botao_frete = ctk.CTkButton(
        janela_menu,
        text="Cotar Frete",
        font=("Roboto", 15, "bold"),
        width=300,
        height=60,
        fg_color="#551A8B",
        hover_color="#9B30FF",
        command=lambda: abrir_cotacao_frete(janela_menu)
    )
    botao_frete.pack(pady=5)

    botao_sair = ctk.CTkButton(
        janela_menu,
        text="Sair",
        font=("Roboto", 15, "bold"),
        width=300,
        height=60,
        fg_color="#CD0000",
        hover_color="#FF0000",
        command=janela_login.destroy
    )
    botao_sair.pack(pady=5)

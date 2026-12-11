# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image


def abrir_calculadora(janela_menu):
    janela_calc = ctk.CTkToplevel(janela_menu)
    janela_calc.geometry("400x700")
    janela_calc.resizable(False, False)
    janela_calc.title("Calculadora")
    janela_calc.grab_set()

    def calcula():
        oper = segmented_button_var.get()
        if oper not in ("X", "/", "+", "-", "RAIZ"):
            status_tit.configure(text="")
            status.configure(text="Selecione um operador!", text_color="red", font=("Roboto", 18, "bold"))
            return

        try:
            v1 = float(num1.get().replace(",", "."))
            v2 = float(num2.get().replace(",", "."))

            if oper == "+":
                resultado = v1 + v2
            elif oper == "-":
                resultado = v1 - v2
            elif oper == "X":
                resultado = v1 * v2
            elif oper == "/":
                if v2 == 0:
                    raise ZeroDivisionError
                resultado = v1 / v2
            elif oper == "RAIZ":
                if v2 == 0:
                    raise ZeroDivisionError
                resultado = v1 ** (1 / v2)

            status_tit.configure(text="Resultado", text_color="white", font=("Roboto", 15, "bold"))
            status.configure(text=round(resultado, 6), text_color="white", font=("Roboto", 48, "bold"))

        except ZeroDivisionError:
            status_tit.configure(text="")
            status.configure(text="Não divide por zero!", text_color="red", font=("Roboto", 18, "bold"))
        except ValueError:
            status_tit.configure(text="")
            status.configure(text="Valores inválidos!", text_color="red", font=("Roboto", 18, "bold"))

    titulo = ctk.CTkLabel(janela_calc, text="Calculadora", font=("Roboto", 40, "bold"))
    titulo.pack(pady=10)

    imagem = ctk.CTkImage(dark_image=Image.open("icon_calc.png"), size=(160, 160))
    visualizar = ctk.CTkLabel(janela_calc, image=imagem, text="")
    visualizar.pack(pady=10)

    num1 = ctk.CTkEntry(janela_calc, placeholder_text="Digite um número", width=300, height=40)
    num1.pack(pady=10)

    segmented_button_var = ctk.StringVar(value="")
    segmented_button = ctk.CTkSegmentedButton(
        janela_calc,
        values=["X", "/", "+", "-", "RAIZ"],
        font=("Roboto", 24, "bold"),
        variable=segmented_button_var
    )
    segmented_button.pack(pady=5)

    num2 = ctk.CTkEntry(janela_calc, placeholder_text="Digite um número", width=300, height=40)
    num2.pack(pady=10)

    botao = ctk.CTkButton(
        janela_calc,
        text="CALCULAR",
        font=("Roboto", 15, "bold"),
        width=300,
        height=45,
        hover_color="#000000",
        command=calcula
    )
    botao.pack(pady=15)

    status_tit = ctk.CTkLabel(janela_calc, text="")
    status_tit.pack(pady=2)

    status = ctk.CTkLabel(janela_calc, text="")
    status.pack(pady=5)

    btn_voltar = ctk.CTkButton(
        janela_calc,
        text="VOLTAR AO MENU",
        font=("Roboto", 13, "bold"),
        fg_color="#CD0000",
        hover_color="#FF0000",
        width=200,
        height=35,
        command=janela_calc.destroy
    )
    btn_voltar.pack(pady=15)

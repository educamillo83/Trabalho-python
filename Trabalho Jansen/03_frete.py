# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image


def abrir_cotacao_frete(janela_menu):
    janela_frete = ctk.CTkToplevel(janela_menu)
    janela_frete.geometry("840x690")
    janela_frete.resizable(True, True)
    janela_frete.title("Cotação de Frete")
    janela_frete.grab_set()

    # Cabeçalho compacto (Logo + Título lado a lado para economizar altura)
    header_frame = ctk.CTkFrame(janela_frete, fg_color="transparent")
    header_frame.pack(pady=(8, 4))

    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(60, 60))
    visualizar = ctk.CTkLabel(header_frame, image=imagem, text="")
    visualizar.pack(side="left", padx=10)

    titulo = ctk.CTkLabel(header_frame, text="COTAÇÃO DE FRETE", font=("Roboto", 26, "bold"))
    titulo.pack(side="left", padx=10)

    frame = ctk.CTkFrame(janela_frete)
    frame.pack(padx=15, pady=5, fill="both", expand=True)

    # ------- 1. DESTINOS -------
    frame_radio_lb = ctk.CTkFrame(frame)
    frame_radio_lb.pack(padx=5, pady=(5, 2), fill="x")

    ctk.CTkLabel(
        frame_radio_lb,
        text="SELECIONE O AEROPORTO DE DESTINO (Origem fixa: Viracopos - SP)",
        font=("Roboto", 14, "bold")
    ).pack(pady=4)

    frame_radio = ctk.CTkFrame(frame, fg_color="black")
    frame_radio.pack(padx=5, pady=3, fill="x")

    radio_destino = ctk.IntVar(value=0)

    destinos_info = [
        (1, "Congonhas - SP", "blue", 102),
        (2, "Guarulhos - SP", "green", 112),
        (3, "Campo de Marte - SP", "grey", 98),
        (4, "Pinto Martins - CE", "teal", 2922),
        (5, "Eduardo Gomes - AM", "red", 6294),
    ]

    for valor, nome, cor, _ in destinos_info:
        campo_frame = ctk.CTkFrame(frame_radio, fg_color=cor)
        campo_frame.pack(side="left", padx=4, pady=4)
        opc = ctk.CTkRadioButton(campo_frame, text=nome, variable=radio_destino, value=valor, font=("Roboto", 12))
        opc.pack(side="left", padx=5, pady=3)

    # ------- 2. TIPO DE EMBALAGEM -------
    frame_emb_lb = ctk.CTkFrame(frame)
    frame_emb_lb.pack(padx=5, pady=(6, 2), fill="x")

    ctk.CTkLabel(frame_emb_lb, text="SELECIONE O TIPO DE EMBALAGEM", font=("Roboto", 14, "bold")).pack(pady=4)

    frame_emb = ctk.CTkFrame(frame, fg_color="black")
    frame_emb.pack(padx=5, pady=3, fill="x")

    radio_embalagem = ctk.StringVar(value="papelao")

    def atualizar_unidades():
        if radio_embalagem.get() == "papelao":
            lbl_larg.configure(text="Largura em MTS (X)")
            lbl_alt.configure(text="Altura em MTS (Y)")
            lbl_prof.configure(text="Profundidade em MTS (Z)")
        else:
            lbl_larg.configure(text="Largura em CM (X)")
            lbl_alt.configure(text="Altura em CM (Y)")
            lbl_prof.configure(text="Profundidade em CM (Z)")

    rb_papelao = ctk.CTkRadioButton(
        frame_emb,
        text="Caixa de Papelão (Metros | Fator 0.26)",
        variable=radio_embalagem,
        value="papelao",
        font=("Roboto", 12, "bold"),
        command=atualizar_unidades
    )
    rb_papelao.pack(side="left", padx=15, pady=6)

    rb_container = ctk.CTkRadioButton(
        frame_emb,
        text="Container (Centímetros | Fator 0.37)",
        variable=radio_embalagem,
        value="container",
        font=("Roboto", 12, "bold"),
        command=atualizar_unidades
    )
    rb_container.pack(side="left", padx=15, pady=6)

    # ------- 3. DIMENSÕES -------
    frame_label_2 = ctk.CTkFrame(frame)
    frame_label_2.pack(padx=5, pady=(6, 2), fill="x")

    ctk.CTkLabel(frame_label_2, text="INFORME AS DIMENSÕES", font=("Roboto", 14, "bold")).pack(pady=4)

    inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
    inputs_frame.pack(padx=5, pady=3, fill="x")

    # Largura (X)
    campo_larg = ctk.CTkFrame(inputs_frame, fg_color="teal")
    campo_larg.pack(side="left", padx=5)
    lbl_larg = ctk.CTkLabel(campo_larg, text="Largura em MTS (X)", font=("Arial", 12, "bold"))
    lbl_larg.pack(anchor="w", pady=(4, 2), padx=5)
    largura = ctk.CTkEntry(campo_larg, placeholder_text="0.00", width=248, height=32)
    largura.pack(side="left", padx=5, pady=(0, 5))

    # Altura (Y)
    campo_alt = ctk.CTkFrame(inputs_frame, fg_color="teal")
    campo_alt.pack(side="left", padx=5)
    lbl_alt = ctk.CTkLabel(campo_alt, text="Altura em MTS (Y)", font=("Arial", 12, "bold"))
    lbl_alt.pack(anchor="w", pady=(4, 2), padx=5)
    altura = ctk.CTkEntry(campo_alt, placeholder_text="0.00", width=248, height=32)
    altura.pack(side="left", padx=5, pady=(0, 5))

    # Profundidade (Z)
    campo_prof = ctk.CTkFrame(inputs_frame, fg_color="teal")
    campo_prof.pack(side="left", padx=5)
    lbl_prof = ctk.CTkLabel(campo_prof, text="Profundidade em MTS (Z)", font=("Arial", 12, "bold"))
    lbl_prof.pack(anchor="w", pady=(4, 2), padx=5)
    prof = ctk.CTkEntry(campo_prof, placeholder_text="0.00", width=248, height=32)
    prof.pack(side="left", padx=5, pady=(0, 5))

    # ------- 4. PESO -------
    frame_peso = ctk.CTkFrame(frame)
    frame_peso.pack(padx=5, pady=5, fill="x")

    campo_peso = ctk.CTkFrame(frame_peso, fg_color="teal")
    campo_peso.pack(padx=5, pady=4, fill="x")
    ctk.CTkLabel(campo_peso, text="Digite o Peso em KG (W)", font=("Arial", 12, "bold")).pack(pady=(3, 2))
    peso = ctk.CTkEntry(campo_peso, placeholder_text="0.00", justify="center", width=770, height=38, font=("Arial", 22, "bold"))
    peso.pack(pady=(0, 5), padx=5)

    # ------- 5. RESULTADO -------
    frame_result = ctk.CTkFrame(frame)
    frame_result.pack(padx=5, pady=4, fill="x")

    campo_res = ctk.CTkFrame(frame_result, fg_color="teal")
    campo_res.pack(padx=5, pady=4, fill="x")
    txt_result = ctk.CTkLabel(campo_res, text="Valor do Frete: R$ 0.00", font=("Arial", 17, "bold"))
    txt_result.pack(pady=6)

    frame_info = ctk.CTkFrame(frame)
    frame_info.pack(padx=5, pady=3, fill="x")

    campo_dest = ctk.CTkFrame(frame_info, fg_color="teal")
    campo_dest.pack(padx=5, pady=3, fill="x")
    txt_rota = ctk.CTkLabel(
        campo_dest,
        text="Origem: Viracopos - SP  |  Destino: Nenhum selecionado  |  Distância: 0 km",
        font=("Arial", 12, "bold")
    )
    txt_rota.pack(pady=4)

    def calcular(event=None):
        destino_id = radio_destino.get()
        if destino_id == 0:
            txt_result.configure(text="Selecione um aeroporto de destino antes de calcular!", text_color="yellow")
            return

        try:
            X = float(largura.get().replace(",", "."))
            Y = float(altura.get().replace(",", "."))
            Z = float(prof.get().replace(",", "."))
            W = float(peso.get().replace(",", "."))
        except ValueError:
            txt_result.configure(text="Preencha todas as medidas e o peso com números válidos!", text_color="yellow")
            return

        nome_destino, D = next((nome, dist) for val, nome, _, dist in destinos_info if val == destino_id)

        if radio_embalagem.get() == "papelao":
            F = 0.26
            tipo_texto = "Caixa de Papelão"
        else:
            F = 0.37
            tipo_texto = "Container"

        # FÓRMULA = ((Y * X * Z * W) * (1 + F)) * (1 + (D * 0.98))
        resultado_final = ((Y * X * Z * W) * (1 + F)) * (1 + (D * 0.98))

        txt_rota.configure(
            text=f"Origem: Viracopos - SP  |  Destino: {nome_destino} ({D} km)  |  Embalagem: {tipo_texto}"
        )
        txt_result.configure(text=f"Valor do Frete: R$ {resultado_final:,.2f}", text_color="white")

    # Ativa o cálculo ao pressionar ENTER em qualquer lugar da janela
    janela_frete.bind("<Return>", calcular)

    botoes_frame = ctk.CTkFrame(frame, fg_color="transparent")
    botoes_frame.pack(pady=8)

    btn_calcular = ctk.CTkButton(botoes_frame, text="CALCULAR FRETE (ENTER)", font=("Roboto", 14, "bold"), width=220, height=38, command=calcular)
    btn_calcular.pack(side="left", padx=10)

    btn_voltar = ctk.CTkButton(
        botoes_frame,
        text="VOLTAR AO MENU",
        font=("Roboto", 14, "bold"),
        fg_color="#CD0000",
        hover_color="#FF0000",
        width=200,
        height=38,
        command=janela_frete.destroy
    )
    btn_voltar.pack(side="left", padx=10)

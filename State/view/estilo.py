import os
from tkinter import Frame, Label, Button, Canvas, PhotoImage, Misc

PASTA = os.path.join(os.path.dirname(__file__), "imagens")
ESCURO, VERDE, LARANJA, CREME, DESTAQUE = "#2b2344", "#5f8f8c", "#e8a75c", "#f7ecd0", "#ffd27f"
FONTE = ("Segoe UI", 9, "bold")


def img(nome):
    return PhotoImage(file=os.path.join(PASTA, nome + ".png"))


def decorar(v):
    j = v.janela
    j.geometry("1280x690")
    j.resizable(False, False)
    v.imagens = {n: img(n) for n in ("fundo", "botao", "menu", "lapis", "borracha")}

    fundo = Label(j, image=v.imagens["fundo"], bd=0)
    fundo.place(x=0, y=0)
    fundo.lower()

    # barra de cima
    barra = v.frame_menu
    barra.pack_forget()
    barra.config(bg=CREME, padx=8, pady=4, highlightthickness=4,
                 highlightbackground=VERDE, highlightcolor=VERDE)
    barra.place(relx=0.5, y=8, anchor="n")
    rotulos = {w.cget("text").strip(" :"): w
               for w in barra.winfo_children() if isinstance(w, Label)}
    for w in barra.winfo_children():
        w.grid_forget()

    def estilo(w, imagem):
        w.config(image=v.imagens[imagem], compound="center", font=FONTE, fg=ESCURO,
                 bg=CREME, activebackground=CREME, activeforeground=ESCURO,
                 bd=0, relief="flat", highlightthickness=0, padx=0, pady=0, cursor="hand2")

    for w, linha, col in ((v.bt_abrir, 0, 0), (v.bt_salvar, 1, 0),
                          (v.btn_limpar, 0, 1), (v.bt_agrupar, 1, 1)):
        estilo(w, "botao")
        w.grid(row=linha, column=col, padx=2, pady=2)

    def ferramenta(nome, imagem, valor, col):
        b = Button(barra, text=nome, image=v.imagens[imagem], compound="top",
                   font=FONTE, fg=ESCURO, bg=LARANJA, bd=3, width=58, cursor="hand2",
                   command=lambda: v.tipo_figura.set(valor))
        b.grid(row=0, column=col, rowspan=2, sticky="ns", padx=3, pady=3)
        return valor, b

    botoes = dict([ferramenta("Lápis", "lapis", "Rabisco", 2),
                   ferramenta("Borracha", "borracha", "Borracha", 3)])

    for nome, linha, col in (("Figura", 0, 4), ("Espessura", 1, 4),
                             ("Cor do preenchimento", 0, 6), ("Cor da Borda", 1, 6),
                             ("Tamanho da tela", 0, 8)):
        rotulos[nome].config(bg=CREME, fg=ESCURO, font=FONTE)
        rotulos[nome].grid(row=linha, column=col, sticky="e", padx=(6, 2))

    for w, linha, col in ((v.menu_figura, 0, 5), (v.menu_espessura, 1, 5),
                          (v.menu_tam, 0, 9), (v.menu_grade, 1, 9)):
        estilo(w, "menu")
        w.config(indicatoron=False)
        w.grid(row=linha, column=col, pady=2)

    v.botao_preenchimento.grid(row=0, column=7)
    v.botao_cor_borda.grid(row=1, column=7)

    # quadro
    v.largura, v.altura = 600, 545
    moldura = Frame(j, bg=ESCURO)
    moldura.place(relx=0.5, y=118, anchor="n")
    v.canvas.pack_forget()
    v.canvas.config(width=v.largura, height=v.altura, highlightthickness=0)
    v.canvas.pack(in_=moldura, padx=5, pady=5)
    Misc.tkraise(v.canvas)

    # ícone que acompanha o mouse
    c = v.canvas
    icones = {"Rabisco": ("lapis", "sw"), "Borracha": ("borracha", "center")}

    def mostrar(e):
        c.delete("icone")
        atual = icones.get(v.tipo_figura.get())
        if atual:
            c.create_image(e.x, e.y, image=v.imagens[atual[0]], anchor=atual[1], tags="icone")

    c.bindtags(c.bindtags() + ("Icone",))
    for evento in ("<Motion>", "<ButtonRelease-1>"):
        c.bind_class("Icone", evento, mostrar)
    c.bind_class("Icone", "<Leave>", lambda e: c.delete("icone"))

    def atualizar(*_):
        for valor, b in botoes.items():
            ativo = v.tipo_figura.get() == valor
            b.config(bg=DESTAQUE if ativo else LARANJA, relief="sunken" if ativo else "raised")
        c.config(cursor="none" if v.tipo_figura.get() in icones else "arrow")

    v.tipo_figura.trace_add("write", atualizar)
    atualizar()


def mostrar_capa(j):
    capa = Canvas(j, highlightthickness=0)
    capa.place(x=0, y=0, relwidth=1, relheight=1)
    capa.imagem = img("capa")
    capa.create_image(0, 0, image=capa.imagem, anchor="nw")
    borda = capa.create_rectangle(474, 554, 806, 644, outline="", width=4)

    def em_cima(e):
        return 476 <= e.x <= 804 and 556 <= e.y <= 642

    def mover(e):
        capa.config(cursor="hand2" if em_cima(e) else "arrow")
        capa.itemconfig(borda, outline="white" if em_cima(e) else "")

    capa.bind("<Motion>", mover)
    capa.bind("<Button-1>", lambda e: capa.destroy() if em_cima(e) else None)

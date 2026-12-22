from tkinter import Tk

from model.modelo import Modelo
from view.visao import Visao
from controller.controlador import Controlador
from view.estilo import mostrar_capa

janela = Tk()
modelo = Modelo()
visao = Visao(janela)
controlador = Controlador(modelo, visao)

mostrar_capa(janela)
janela.mainloop()

import tkinter as tk

def gerar_tabuada():
    valor = entrada.get()
    if valor.strip() == "":
        resultado_label.config(text="Digite um número!")
    else:
        try:
            n = int(valor)
            tabuada = ""
            for i in range(1,11):
                tabuada += f"{n} x {i} = {n*i}\n"
            resultado_label.config(text=tabuada)
        except ValueError:
             resultado_label.config(text="Digite apenas números!") 
    
#Criando a janela
janela = tk.Tk()
janela.title("Tabuada Interativa")
janela.geometry("300x400")

#Caixa de entrada
entrada = tk.Entry(janela)
entrada.pack(pady=10,anchor="center")

#Botao
botao = tk.Button(janela, text="Gerar Tabuada", command=gerar_tabuada)
botao.pack(pady=5, anchor="center")


#Área de resultado
resultado_label = tk.Label(janela, text="", justify="left")
resultado_label.pack()

#Iniciar Interface
janela.mainloop()
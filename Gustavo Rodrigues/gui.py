# #ao invés de char TKINTER, usaremos apenas tk
# import tkinter as tk
# #Graphical user Interface


# #Instanciamos uma interface TK
# tela = tk.Tk()
# tela.geometry("400x300")
# tela.title("Minha janela TK!")

# #Widgets 
# meu_botao = tk.Button(text="Aperta aqui!")
# meu_botao2 = tk.Button(text="Aperta aqui 2!")

# #Posicionar o widget
# meu_botao.pack(anchor="w")
# meu_botao2.pack()

# tela.mainloop()

import customtkinter as ctk
ctk.set_appearance_mode("dark")
#blue, dark-blue, green
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.geometry("400x300")
root.title("Interface Mordena!")

def testar_botao():
    print("Oh, deu certo!")
    #resgatamos o valor digitado no ENTRY.
    try:
        valor_digitado = int(meu_entry.get().strip()) #nome da variável

        if valor_digitado > 150:
            titulo_label.configure(text="Valor muito alto...", text_color="FF0000", font=ctk.CTkFont(size=18), fg_color="white")
            #abortamos a função para que nada mais seja executado.
            return
    except ValueError:
        titulo_label.configure(text="Somente números!", text_color="FF0000", font=ctk.CTkFont(size=18), fg_color="white")
    # except TypeError:
    #     print("Err na comparação")
    # except:
    #     print("Algo deu errado, tente novamente")


titulo_label = ctk.CTkLabel(root, text="Meu primeiro título!")
meu_botao = ctk.CTkButton(root, text="Aperte aqui!", command=testar_botao)
meu_botao2 = ctk.CTkButton(root, text="Aperte aqui!", command=testar_botao)
meu_botao3 = ctk.CTkButton(root, text="Aperte aqui!", command=testar_botao)
meu_entry = ctk.CTkEntry(root, placeholder_text="Sua idade...")

meu_entry.grid(column=0, row=3)
#padding = espaçamento
titulo_label.grid(column=0, row=0, padx=40, pady=(40, 10), columnspan=2)
meu_botao.grid(column=1, row=1)
meu_botao2.grid(column=0, row=1)
meu_botao3.grid(column=0, row=2, columnspan=2, sticky="nsew")
#pesos das colunas, ou seja, quem pode AUMENTAR se possível
root.grid_columnconfigure(1, weight=1)
#root.grid_rowconfigure(2, weight=1)

root.mainloop()



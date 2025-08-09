import customtkinter as ctk

ctk.set_appearance_mode("dark")
#blue, dark-blue, green
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.geometry("400x300")
root.title("Calculadora de dias vividos")


titulo_label = ctk.CTkLabel(root, text="Calculadora de dias!", font=ctk.CTkFont(size=20))
titulo_label.grid(column=0, row=0, padx=40, pady=(40, 10), columnspan=2)


def calcular():
    try:
        valor_digitado = int(entry.get().strip())
        if valor_digitado > 150:
            resultado_label.configure(text="Valor muito alto...", text_color="red")
            return
        elif valor_digitado <= 150:
            valor = int(valor_digitado * 365.25)
            resultado_label.configure(text=f"Você viveu {valor} dias.", text_color="green")
            return
    except ValueError:
        resultado_label.configure(text="Somente números!", text_color="red")






linha_label2 = ctk.CTkLabel(root, text="Sua idade em anos:")
linha_label2.grid(column=0, row=1, padx=40, pady=(10, 10), sticky="w")

entry = ctk.CTkEntry(root, placeholder_text="Sua idade...")
entry.grid(column=1, row=1, padx=40, pady=(10, 10))

botao = ctk.CTkButton(root, text="Calcular!", command=calcular)
botao.grid(column=1, row=2)

resultado_label = ctk.CTkLabel(root, text="", font=ctk.CTkFont(size=18))
resultado_label.grid(column=0, row=3, columnspan=2, padx=40, pady=20)



root.mainloop()



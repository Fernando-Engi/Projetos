import tkinter as tk

#iniciando minha página
pag = tk.Tk()
pag.title("Verificar seu salário")
pag.geometry("900x700")

#configuração inicial do header
head = tk.Frame(pag, bg="#1D6D23", height=70)
head.pack(fill="x")
head.pack_propagate(False)
tk.Label(head, text="CALCULE SEU SALÁRIO LÍQUIDO", bg="#1D6D23",
         font=("Arial", 25), fg="black").pack(expand=True)

#MAIN ORGANIZAÇÃO DO LAYOUT
main = tk.Frame(pag, bg="#A5D6A7")
main.pack(fill="both", expand=True)

# Divide o main em duas colunas iguais
main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=1)

# Frames da esquerda e direita (cada um ficará centralizado dentro de sua metade)
left_frame = tk.Frame(main, bg="#A5D6A7")
right_frame = tk.Frame(main, bg="#A5D6A7")

# Posiciona os frames nas duas colunas
left_frame.grid(row=0, column=0, sticky="n", padx=(20,10), pady=20)
right_frame.grid(row=0, column=1, sticky="n", padx=(10,20), pady=20)

#configuração inicial do footer
footer = tk.Frame(pag, bg="#1D6D23", height=70)
footer.pack(fill="x")
footer.pack_propagate(False)

#Funções
def calcular():
    try:
        salario = float(salariobruto.get().strip().replace(",", "."))
        dep = int(dependentes.get().strip())
        vt = salario * 0.06
        vr = salario * 0.038
        ps = 180 * (1 + dep)

        if salario <= 1518:
            inss = salario * 0.075
        elif salario < 2793.88:
            inss = salario * 0.09
        elif salario < 4190.83:
            inss = salario * 0.12
        elif salario < 8157.41:
            inss = salario * 0.14
        else:
            inss = 8157.41 * 0.14

        if salario <= 1903.98:
            irrf = 0.0
        elif salario < 2826.65:
            irrf = salario * 0.075
        elif salario < 3751.05:
            irrf = salario * 0.15
        elif salario < 4664.68:
            irrf = salario * 0.225
        else:
            irrf = salario * 0.275

        # atualiza valores (formatado)
        valet.set(f"R${vt:.2f}")
        valeref.set(f"R${vr:.2f}")
        planoS.set(f"R${ps:.2f}")
        ins.set(f"R${inss:.2f}")
        irf.set(f"R${irrf:.2f}")

        desctotal = vt + vr + ps + inss + irrf
        salarioliq = salario - desctotal

        total.set(f"R${desctotal:.2f}")
        salarioliquido.set(f"R${salarioliq:.2f}")

    except Exception:
        total.set("Erro")
        salarioliquido.set("Erro")

def limpar():
    salariobruto.delete(0, tk.END)
    dependentes.delete(0, tk.END)
    for var in (valet, valeref, planoS, ins, irf, total, salarioliquido):
        var.set("R$ 0.00")

#LEFT FRAME (entradas)
tk.Label(left_frame, text="Informações", bg="#A5D6A7", font=("Arial", 30)).pack(pady=(0,20))

tk.Label(left_frame, text="Informe seu salário bruto:", bg="#A5D6A7", font=("Arial", 15)).pack(anchor="center", pady=(6,4))
salariobruto = tk.Entry(left_frame, font=("Arial", 16), width=22)
salariobruto.pack(anchor="center", pady=6)

tk.Label(left_frame, text="Informe quantas pessoas você sustenta (dependentes):", bg="#A5D6A7", font=("Arial", 15)).pack(anchor="center", pady=(10,4))
dependentes = tk.Entry(left_frame, font=("Arial", 16), width=12)   # width maior para não ficar pequena
dependentes.pack(anchor="center", pady=6)

# botões centralizados no left_frame
btncalc = tk.Button(left_frame, text="Calcular salário líquido", font=("Arial", 14), width=22, command=calcular)
btncalc.pack(anchor="center", pady=(30,8))
btnlimpar = tk.Button(left_frame, text="Limpar informações", font=("Arial", 14), width=22, command=limpar)
btnlimpar.pack(anchor="center", pady=6)

# RIGHT FRAME (resultados) 
tk.Label(right_frame, text="Descontos", bg="#A5D6A7", font=("Arial", 30)).pack(pady=(0,20))

# StringVars para os resultados
valeref = tk.StringVar(value="R$ 0.00")
valet = tk.StringVar(value="R$ 0.00")
planoS = tk.StringVar(value="R$ 0.00")
ins = tk.StringVar(value="R$ 0.00")
irf = tk.StringVar(value="R$ 0.00")
total = tk.StringVar(value="R$ 0.00")
salarioliquido = tk.StringVar(value="R$ 0.00")

content = tk.Frame(right_frame, bg="#A5D6A7")
content.pack()

tk.Label(content, text="Vale-refeição:", font=("Arial", 18), bg="#A5D6A7").grid(row=0, column=0, sticky="e", padx=(0,12), pady=6)
tk.Label(content, textvariable=valeref, font=("Arial", 16), bg="#FFFFFF", width=12, anchor="w").grid(row=0, column=1, pady=6)

tk.Label(content, text="Vale-transporte:", font=("Arial", 18), bg="#A5D6A7").grid(row=1, column=0, sticky="e", padx=(0,12), pady=6)
tk.Label(content, textvariable=valet, font=("Arial", 16), bg="#FFFFFF", width=12, anchor="w").grid(row=1, column=1, pady=6)

tk.Label(content, text="Plano de saúde:", font=("Arial", 18), bg="#A5D6A7").grid(row=2, column=0, sticky="e", padx=(0,12), pady=6)
tk.Label(content, textvariable=planoS, font=("Arial", 16), bg="#FFFFFF", width=12, anchor="w").grid(row=2, column=1, pady=6)

tk.Label(content, text="INSS:", font=("Arial", 18), bg="#A5D6A7").grid(row=3, column=0, sticky="e", padx=(0,12), pady=6)
tk.Label(content, textvariable=ins, font=("Arial", 16), bg="#FFFFFF", width=12, anchor="w").grid(row=3, column=1, pady=6)

tk.Label(content, text="IRRF:", font=("Arial", 18), bg="#A5D6A7").grid(row=4, column=0, sticky="e", padx=(0,12), pady=6)
tk.Label(content, textvariable=irf, font=("Arial", 16), bg="#FFFFFF", width=12, anchor="w").grid(row=4, column=1, pady=6)

tk.Label(content, text="TOTAL:", font=("Arial", 22), bg="#A5D6A7").grid(row=5, column=0, sticky="e", padx=(0,12), pady=(12,6))
tk.Label(content, textvariable=total, font=("Arial", 18), bg="#FFFFFF", width=12, anchor="w").grid(row=5, column=1, pady=(12,6))

tk.Label(content, text="Salário líquido:", font=("Arial", 20), bg="#A5D6A7").grid(row=6, column=0, sticky="e", padx=(0,12), pady=(16,6))
tk.Label(content, textvariable=salarioliquido, font=("Arial", 18), bg="#FFFFFF", width=14, anchor="w").grid(row=6, column=1, pady=(16,6))

pag.mainloop()
#fim
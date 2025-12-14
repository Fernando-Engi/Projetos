import tkinter as tk
from tkinter import messagebox as ms

nota = tk.Tk()
nota.title("Média final das matérias")
nota.state("zoomed")

head = tk.Frame(nota, bg="#111827", height=50)
head.pack(fill="x")
head.pack_propagate(False)

main = tk.Frame(nota, bg="#E5E7EB")
main.pack(fill="both", expand=True)

footer = tk.Frame(nota, bg="#111827", height=80)
footer.pack(fill="x")


# FUNÇÕES

def calcular():
    try:
        #estatística
        estp1 = float(p1est.get())
        estp2 = float(p2est.get())
        estt1 = float(t1est.get())
        estt2 = float(t2est.get())
        estpi = float(piest.get())

        pest = estp1 * 0.5 + estp2 * 0.5
        test = estt1 * 0.4 + estt2 * 0.4 + estpi * 0.2
        estmedia = (pest * 0.5 + test * 0.5)
        mediaest.set(f"{estmedia:.2f}")

        #matematica discreta
        matp1 = float(p1mat.get())
        matp2 = float(p2mat.get())
        matt1 = float(t1mat.get())
        matt2 = float(t2mat.get())
        matpi = float(pimat.get())

        pmat = matp1 * 0.5 + matp2 * 0.5
        tmat = matt1 * 0.5 + matt2 * 0.5
        matmedia = pmat * 0.6 + tmat * 0.4
        mediamat.set(f"{matmedia:.2f}")

        #front-end
        fep1 = float(p1fe.get())
        fep2 = float(p2fe.get())
        fet1 = float(t1fe.get())
        fet2 = float(t2fe.get())
        fepi = float(pife.get())

        pfe = fep1 * 0.5 + fep2 * 0.5
        tfe = fet1 * 0.3 + fet2 * 0.3 + fepi * 0.4
        femedia = pfe * 0.6 + tfe * 0.4
        mediafe.set(f"{femedia:.2f}")

        #ux/ui
        uxp1 = float(p1ux.get())
        uxp2 = float(p2ux.get())
        uxt1 = float(t1ux.get())
        uxt2 = float(t2ux.get())
        uxpi = float(piux.get())

        pux = uxp1 * 0.5 + uxp2 * 0.5
        tux = uxt1 * 0.4 + uxt2 * 0.4 + uxpi * 0.2
        uxmedia = pux * 0.5 + tux * 0.5
        mediaux.set(f"{uxmedia:.2f}")

        #ética
        eticap1 = float(p1etica.get())
        eticap2 = float(p2etica.get())
        eticat1 = float(t1etica.get())
        eticat2 = float(t2etica.get())
        eticapi = float(pietica.get())

        petica = eticap1 * 0.5 + eticap2 * 0.5
        tetica = eticat1 * 0.5 + eticat2 * 0.5
        eticamedia = petica * 0.6 + tetica * 0.4
        mediaetica.set(f"{eticamedia:.2f}")

    except:
        ms.showerror("ERRO", "Preencha todos os campos\ne digite\nvalores válidos")


def limpar():
    def limpar():
    # Lista de todos os campos de entrada (Entry)
     entries = [
        p1est, p2est, p1mat, p2mat, p1etica, p2etica, p1ux, p2ux, p1fe, p2fe, piest,
        pimat, pietica, piux, pife, t1est, t1mat, t1etica, t1fe, t1ux, t2est, t2etica,
        t2fe, t2mat, t2ux
    ]
    
    # Usando um for para limpar todos os campos
     for entry in entries:
        entry.delete(0, tk.END)
    
    # Limpando as variáveis associadas a cada média
    mediaest.set("")
    mediamat.set("")
    mediafe.set("")
    mediaux.set("")
    mediaetica.set("")



tk.Label(head, text="Calcule a sua média final das matérias", bg="#111827", font=("Arial", 21), fg=("#ffffff")).pack()

tk.Label(main, text="MATÉRIA", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=0, padx=20, pady=5)

tk.Label(main, text="P1", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=1, padx=20, pady=5)

tk.Label(main, text="P2", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=2, padx=20, pady=5)

tk.Label(main, text="T1", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=3, padx=20, pady=5)

tk.Label(main, text="T2", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=4, padx=20, pady=5)

tk.Label(main, text="PI", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=5, padx=20, pady=5)

tk.Label(main, text="MÉDIA", bg="#E5E7EB", font=("Arial", 30, "bold"),width=7).grid(row=0, column=6, padx=20, pady=5)


# ESTATÍSTICA
tk.Label(main, text="Estatística", bg="#E5E7EB", font=("Arial", 25,)).grid(row=1, column=0, padx=25, pady=25)

p1est = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p1est.grid(row=1, column=1)

p2est = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p2est.grid(row=1, column=2)

t1est = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t1est.grid(row=1, column=3)

t2est = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t2est.grid(row=1, column=4)

piest = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
piest.grid(row=1, column=5)

mediaest = tk.StringVar()
tk.Label(main, textvariable=mediaest, font=("Arial", 25), bg="#E5E7EB", width=7,justify="right").grid(row=1, column=6, padx=5, pady=5)


# MATEMÁTICA DISCRETA
tk.Label(main, text="Matemática\nDiscreta", bg="#E5E7EB", font=("Arial", 25,)).grid(row=2, column=0, padx=25, pady=25)

p1mat = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p1mat.grid(row=2, column=1)

p2mat = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p2mat.grid(row=2, column=2)

t1mat = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t1mat.grid(row=2, column=3)

t2mat = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t2mat.grid(row=2, column=4)

pimat = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
pimat.grid(row=2, column=5)

mediamat = tk.StringVar()
tk.Label(main, textvariable=mediamat, font=("Arial", 25), bg="#E5E7EB", width=7,justify="right").grid(row=2, column=6, padx=5, pady=5)

# FRONT-END
tk.Label(main, text="Front-End", bg="#E5E7EB", font=("Arial", 25,)).grid(row=3, column=0, padx=25, pady=25)

p1fe = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p1fe.grid(row=3, column=1)

p2fe = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p2fe.grid(row=3, column=2)

t1fe = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t1fe.grid(row=3, column=3)

t2fe = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t2fe.grid(row=3, column=4)

pife = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
pife.grid(row=3, column=5)

mediafe = tk.StringVar()
tk.Label(main, textvariable=mediafe, font=("Arial", 25), bg="#E5E7EB", width=7,justify="right").grid(row=3, column=6, padx=5, pady=5)


# UX/UI
tk.Label(main, text="UX/UI", bg="#E5E7EB", font=("Arial", 25,)).grid(row=4, column=0, padx=25, pady=25)

p1ux = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p1ux.grid(row=4, column=1)

p2ux = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p2ux.grid(row=4, column=2)

t1ux = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t1ux.grid(row=4, column=3)

t2ux = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t2ux.grid(row=4, column=4)

piux = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
piux.grid(row=4, column=5)

mediaux = tk.StringVar()
tk.Label(main, textvariable=mediaux, font=("Arial", 25), bg="#E5E7EB", width=7,justify="right").grid(row=4, column=6, padx=5, pady=5)


# ÉTICA
tk.Label(main, text="Ética", bg="#E5E7EB", font=("Arial", 25,)).grid(row=5, column=0, padx=25, pady=25)

p1etica = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p1etica.grid(row=5, column=1)

p2etica = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
p2etica.grid(row=5, column=2)

t1etica = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t1etica.grid(row=5, column=3)

t2etica = tk.Entry(main, width=7, font=("Arial", 22),justify="center")
t2etica.grid(row=5, column=4)

pietica = tk.Entry(main, width=7,font=("Arial", 22),justify="center")
pietica.grid(row=5, column=5)

mediaetica = tk.StringVar()
tk.Label(main, textvariable=mediaetica, font=("Arial", 25), bg="#E5E7EB", width=7,justify="right").grid(row=5, column=6, padx=5, pady=5)


btncalc = tk.Button(footer, text="Calcular", font=("Arial", 30), bg="#2563EB", fg="white", width=26, height=1, command=calcular)
btncalc.grid(row=0, column=0, padx=100, pady=8)

btnclear = tk.Button(footer, text="Limpar", font=("Arial", 30), bg="#9CA3AF", fg="black", width=26, height=1, command=limpar)
btnclear.grid(row=0, column=1, padx=10, pady=8)

nota.mainloop()

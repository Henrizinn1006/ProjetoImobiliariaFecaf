import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from orcamento import OrcamentoAluguel


# FUNÇÃO PRINCIPAL
# ====================
def calcular_orcamento():
    tipo = tipo_var.get()
    quartos = quartos_var.get()
    garagem = garagem_var.get()
    vagas = vagas_var.get()
    criancas = criancas_var.get()

    orc = OrcamentoAluguel(tipo, quartos, garagem, vagas, criancas)
    valor = orc.calcular()

    resultado_var.set(f"Valor Mensal: R$ {valor}\nContrato: R$ 2000 (5x de R$ 400)")
    janela.orcamento_atual = orc


def exportar_csv():
    if not hasattr(janela, "orcamento_atual"):
        messagebox.showerror("Erro", "Calcule o orçamento primeiro!")
        return

    arquivo = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("Arquivo CSV", "*.csv")]
    )

    if not arquivo:
        return

    parcelas = janela.orcamento_atual.gerar_parcelas()

    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Parcela", "Valor"])
        writer.writerows(parcelas)

    messagebox.showinfo("Sucesso", "Arquivo CSV gerado com sucesso!")


# JANELA
# ===================================
janela = tk.Tk()
janela.title("Orçamento Imobiliária R.M")
janela.geometry("400x500")
janela.configure(bg="#1e1e1e")


# VARIÁVEIS
# ===============================
tipo_var = tk.StringVar(value="Apartamento")
quartos_var = tk.IntVar(value=1)
garagem_var = tk.BooleanVar()
vagas_var = tk.IntVar(value=0)
criancas_var = tk.BooleanVar(value=True)
resultado_var = tk.StringVar()

# ESTILO
# =============================
style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#1e1e1e", foreground="white")
style.configure("TButton", padding=6)

# COMPONENTES
# ==================================
ttk.Label(janela, text="Tipo de Imóvel").pack(pady=5)
ttk.Combobox(janela, textvariable=tipo_var,
             values=["Apartamento", "Casa", "Estúdio"]).pack()

ttk.Label(janela, text="Quantidade de Quartos").pack(pady=5)
ttk.Entry(janela, textvariable=quartos_var).pack()

ttk.Checkbutton(janela, text="Garagem", variable=garagem_var).pack(pady=5)

ttk.Label(janela, text="Vagas (apenas Estúdio)").pack(pady=5)
ttk.Entry(janela, textvariable=vagas_var).pack()

ttk.Checkbutton(janela, text="Possui Crianças",
                variable=criancas_var).pack(pady=5)

ttk.Button(janela, text="Calcular Orçamento",
           command=calcular_orcamento).pack(pady=10)

ttk.Button(janela, text="Exportar CSV",
           command=exportar_csv).pack()

ttk.Label(janela, textvariable=resultado_var,
          wraplength=350, anchor="center").pack(pady=20)

janela.mainloop()

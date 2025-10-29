import tkinter as tk
from tkinter import messagebox
import sqlite3

con = sqlite3.connect("pessoas2.db")
cur = con.cursor()


cur.execute("DROP TABLE IF EXISTS pessoas2")


cur.execute("""
    CREATE TABLE IF NOT EXISTS pessoas2 (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        endereco TEXT NOT NULL
    )
""")
con.commit()


def salvar_nome():
    nome = entrada_nome.get().strip()
    endereco = entrada_endereco.get().strip()

    if nome == "" or endereco == "":
        messagebox.showwarning("Atenção", "Digite o nome e o endereço antes de salvar!")
        return
    
    cur.execute("INSERT INTO pessoas2 (nome, endereco) VALUES (?, ?)", (nome, endereco))
    con.commit()
    messagebox.showinfo("Sucesso", f"Nome '{nome}' e endereço salvos com sucesso!")
    
    entrada_nome.delete(0, tk.END)
    entrada_endereco.delete(0, tk.END)


janela = tk.Tk()
janela.title("Cadastro de Nomes e Endereços")
janela.geometry("350x250")


rotulo_nome = tk.Label(janela, text="Digite o nome:")
rotulo_nome.pack(pady=5)

entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack(pady=5)


rotulo_endereco = tk.Label(janela, text="Digite o endereço:")
rotulo_endereco.pack(pady=5)

entrada_endereco = tk.Entry(janela, width=40)
entrada_endereco.pack(pady=5)


botao_salvar = tk.Button(janela, text="Salvar", command=salvar_nome)
botao_salvar.pack(pady=10)

botao_sair = tk.Button(janela, text="Fechar", command=janela.destroy)
botao_sair.pack(pady=5)

janela.mainloop()


con.close()

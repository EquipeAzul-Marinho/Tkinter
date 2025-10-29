import tkinter as tk
from tkinter import messagebox
import sqlite3

con = sqlite3.connect("pessoas3.db")
cur = con.cursor()


cur.execute("DROP TABLE IF EXISTS pessoas3")


cur.execute("""
    CREATE TABLE IF NOT EXISTS pessoas3 (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        endereco TEXT NOT NULL,
        cep TEXT NOT NULL
    )
""")
con.commit()


def salvar_nome():
    nome = entrada_nome.get().strip()
    endereco = entrada_endereco.get().strip()
    cep = entrada_cep.get().strip()

    if nome == "" or endereco == "" or cep == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos antes de salvar!")
        return
    
    cur.execute("INSERT INTO pessoas3 (nome, endereco, cep) VALUES (?, ?, ?)", (nome, endereco, cep))
    con.commit()
    messagebox.showinfo("Sucesso", f"Nome '{nome}', endereço e CEP salvos com sucesso!")
    
    entrada_nome.delete(0, tk.END)
    entrada_endereco.delete(0, tk.END)
    entrada_cep.delete(0, tk.END)


janela = tk.Tk()
janela.title("Cadastro de Nomes, Endereços e CEP")
janela.geometry("350x300")


rotulo_nome = tk.Label(janela, text="Digite o nome:")
rotulo_nome.pack(pady=5)

entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack(pady=5)


rotulo_endereco = tk.Label(janela, text="Digite o endereço:")
rotulo_endereco.pack(pady=5)

entrada_endereco = tk.Entry(janela, width=40)
entrada_endereco.pack(pady=5)

rotulo_cep = tk.Label(janela, text="Digite o CEP:")
rotulo_cep.pack(pady=5)

entrada_cep = tk.Entry(janela, width=40)
entrada_cep.pack(pady=5)


botao_salvar = tk.Button(janela, text="Salvar", command=salvar_nome)
botao_salvar.pack(pady=10)

botao_sair = tk.Button(janela, text="Fechar", command=janela.destroy)
botao_sair.pack(pady=5)

janela.mainloop()


con.close()

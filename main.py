from tkinter import *
import sqlite3
from tkinter import messagebox

#definindo a janela
root = Tk()
root.title("Sistema de Gerenciamento de Viaturas")
root.geometry("500x500")

#Bancos de dados
#criando/conectando ao banco de dados
conn = sqlite3.connect("viaturas.db")

#criando o cursor
cursor = conn.cursor()

#criando tabelas
'''
cursor.execute("""CREATE TABLE viaturas (
                numero INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                estado TEXT NOT NULL,
                responsavel TEXT NOT NULL
                    )""")
'''



#criando caixas de texto
estado = Entry(root,width=50,bg="white")
estado.grid(row=0,column=1, padx=10,pady=10)

responsavel = Entry(root,width=50,bg="white")
responsavel.grid(row=1,column=1, padx=10,pady=10)

estado_label = Label(root,text="Estado")
estado_label.grid(row=0,column=0,padx=10,pady=10)

responsavel_label = Label(root,text="Responsavel")
responsavel_label.grid(row=1,column=0)

#criando função enviar
def enviar():
    cursor.execute("""INSERT INTO viaturas 
                        (estado, responsavel) 
                        VALUES (?,?)""",
              (estado.get(),responsavel.get()))
    conn.commit()
    messagebox.showinfo("Enviado","Enviado")
#limpando caixas de texto
    estado.delete(0, END)
    responsavel.delete(0, END)
#criando botao de enviar

enviar_btn = Button(root, text="Enviar", bg="green", command=enviar)
enviar_btn.grid(row=2,column=0, columnspan=3 , pady=10, padx=10, ipadx=100)
#criando funcao de consulta
def consultar():
    cursor.execute("""SELECT *, oid FROM viaturas""")
    resultado = cursor.fetchall()
    resultado_imprimir = ''
    for linha in resultado:
        resultado_imprimir += str(linha) + "\n"
        consulta_label.config(text=resultado_imprimir)
    return resultado_imprimir
#criando botao de consulta
consulta_btn = Button(root,text="Consultar",command=consultar)
consulta_btn.grid(row=2,column=0,padx=10,pady=10, rowspan=2)

consulta_label = Label(root, text="")
consulta_label.grid(row=4, column=1, padx=10, pady=10, rowspan=2, columnspan=3)

#criando funcao deletar
def deletar():
    cursor.execute("""DELETE FROM viaturas""")
    conn.commit()
    messagebox.showinfo("Deletado","Deletado")
#limpando caixas de texto
    estado.delete(0, END)
    responsavel.delete(0, END)
#criando botao deletar
deletar_btn = Button(root, text="Deletar", bg="red",command=deletar)
deletar_btn.grid(row=3,column=0, pady=10, padx=10, ipadx=100, columnspan=2)

#Commit das mudanças
conn.commit()

#loop principal
root.mainloop()
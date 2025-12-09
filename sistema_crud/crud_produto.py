import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from db.conexao_banco import criar_conexao

conexao, cursor = criar_conexao()

# Funções CRUD
def inserirProduto(nome, descricao, preco, quantidade):
    cursor.execute("INSERT INTO produtos (nome, descricao, preco, quantidade) VALUES (?, ?, ?, ?)",
        (nome, descricao, preco, quantidade)
    )
    conexao.commit()

def listarProdutos():
    cursor.execute("SELECT * FROM produtos")
    return cursor.fetchall()

def atualizarProduto(id, nome, descricao, preco, quantidade):
    cursor.execute("UPDATE produtos SET nome=?, descricao=?, preco=?, quantidade=? WHERE id=?",
        (nome, descricao, preco, quantidade, id)
    )
    conexao.commit()

def deletarProduto(id):
    cursor.execute("DELETE FROM produtos WHERE id=?", (id,))
    conexao.commit()


import sqlite3

def criar_conexao():
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()

    # Cria a tabela caso não exista
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        descricao TEXT NOT NULL,
        preco REAL NOT NULL,
        quantidade INTEGER NOT NULL
    )
    """)

    conexao.commit()
    return conexao, cursor

# Permite rodar o arquivo individualmente para criar o banco manualmente
if __name__ == "__main__":
    criar_conexao()
    print("Banco de dados e tabela 'produtos' criados com sucesso!")

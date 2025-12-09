from conexao_banco import criar_conexao

conexao, cursor = criar_conexao()

# Apaga todos os registros
cursor.execute("DELETE FROM produtos")  
conexao.commit()

print("Tabela limpa com sucesso!")

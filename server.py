import json  # importa o formato de dados "JSON"
from http.server import BaseHTTPRequestHandler  # cria o servidor e envia as requisições para o mesmo
from http.server import HTTPServer  # inicia o servidor 
from db.conexao_banco import criar_conexao
from sistema_crud.crud_produto import inserirProduto, listarProdutos, atualizarProduto, deletarProduto 


# Função para enviar cabeçalhos JSON
class Servidor(BaseHTTPRequestHandler):
    def _set_headers(self, status=200):
        self.send_response(status) 
        self.send_header('Content-Type', 'application/json')
        self.end_headers() 
    
    
    # Função para ler JSON enviado pelo cliente
    def _ler_json(self):
        tamanho = int(self.headers.get('Content-Length', 0)) 
        dados_brutos = self.rfile.read(tamanho) 
        if dados_brutos:
            return json.loads(dados_brutos)
        return {}

    
    # Rota GET
    def do_GET(self):
        if self.path == "/produtos":
            produtos = listarProdutos()
            lista = []

            for produto_unidade in produtos:
                lista.append({
                    "id": produto_unidade[0],
                    "nome": produto_unidade[1],
                    "descricao": produto_unidade[2],
                    "preco": produto_unidade[3],
                    "quantidade": produto_unidade[4]
                })

            self._set_headers(200) 
            self.wfile.write(json.dumps(lista).encode('utf-8')) 
           
        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({"Erro": "Rota não encontrada"}).encode('utf-8'))

    
    # Rota POST 
    def do_POST(self):
        if self.path == "/produtos": 
            dados = self._ler_json()

            inserirProduto(
                dados.get("nome"),
                dados.get("descricao"),
                dados.get("preco"),
                dados.get("quantidade")
            )

            self._set_headers(201) 
            self.wfile.write(json.dumps({"Menssagem": "Produto criado"}).encode('utf-8')) 
        else:
            self._set_headers(404) 
            self.wfile.write(json.dumps({"Erro": "Rota não foi encontrada"}).encode('utf-8'))


    # Rota PUT 
    def do_PUT(self):
        if self.path.startswith("/produtos/"):   
            id = self.path.split("/")[-1] 
            dados = self._ler_json()

            atualizarProduto(
                id,
                dados.get("nome"),
                dados.get("descricao"),
                dados.get("preco"),
                dados.get("quantidade")
            )

            self._set_headers(200) 
            self.wfile.write(json.dumps({"Menssagem": "Produto atualizado"}).encode('utf-8')) 
        else:
            self._set_headers(404) 
            self.wfile.write(json.dumps({"Erro": "Rota não foi encontrada"}).encode('utf-8'))


    # Rota DELETE 
    def do_DELETE(self):
        if self.path.startswith("/produtos/"):  
            id = self.path.split("/")[-1] 

            deletarProduto(id)

            self._set_headers(200) 
            self.wfile.write(json.dumps({"Menssagem": "Produto deletado"}).encode('utf-8')) 
        else:
            self._set_headers(404) 
            self.wfile.write(json.dumps({"Erro": "Rota não foi encontrada"}).encode('utf-8'))


# Função para rodar o servidor
def iniciar_servidor(classe_servidor=HTTPServer, classe_rotas=Servidor, porta=8000):
    endereco_servidor = ('', porta)  # endereço em que o servidor vai rodar

    servidor_http = classe_servidor(endereco_servidor, classe_rotas)  # cria o servidor HTTP
            
    print(f"Servidor rodando em http://127.0.0.1:{porta}")  # mensagem no terminal
            
    servidor_http.serve_forever()  # mantém o servidor ativo, escutando requisições


# Garante que o servidor só execute quando o arquivo for rodado diretamente
if __name__ == "__main__":
    iniciar_servidor()

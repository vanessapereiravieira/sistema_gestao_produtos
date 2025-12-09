import tkinter as tk                
import customtkinter as ctk
from tkinter import messagebox, simpledialog
from PIL import Image
from crud_produto import inserirProduto, listarProdutos, atualizarProduto, deletarProduto

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


class SistemaTK:
    def __init__(self, root):
        self.root = root
        self.root.title("SCM")
        self.root.geometry("400x350")

        # Cabeçalho
        header = ctk.CTkLabel(root, text="SCM", font=("Arial", 16, "bold"))
        header.pack(pady=10)

        # Botões principais com hover 
        ctk.CTkButton(
            root,
            text="Cadastrar Produto",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=self.janela_cadastrar
        ).pack(pady=5)

        ctk.CTkButton(
            root,
            text="Listar Produtos",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=self.janela_listar
        ).pack(pady=5)

        ctk.CTkButton(
            root,
            text="Atualizar Produto",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=self.janela_atualizar
        ).pack(pady=5)

        ctk.CTkButton(
            root,
            text="Deletar Produto",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=self.janela_deletar
        ).pack(pady=5)

        ctk.CTkButton(
            root,
            text="Sair",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=root.quit
        ).pack(pady=5)


    # -------------------- CADASTRAR --------------------
    def janela_cadastrar(self):
        win = ctk.CTkToplevel(self.root)
        win.title("Cadastrar Produto")
        win.geometry("350x250")

        # Configura colunas para centralizar botão
        win.grid_columnconfigure(0, weight=1)
        win.grid_columnconfigure(1, weight=1)

        # Labels e Entrys alinhados
        ctk.CTkLabel(win, text="Nome:").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        entry_nome = ctk.CTkEntry(win)
        entry_nome.grid(row=0, column=1, padx=10, pady=5)

        ctk.CTkLabel(win, text="Descrição:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        entry_descricao = ctk.CTkEntry(win)
        entry_descricao.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(win, text="Preço:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        entry_preco = ctk.CTkEntry(win)
        entry_preco.grid(row=2, column=1, padx=10, pady=5)

        ctk.CTkLabel(win, text="Quantidade:").grid(row=3, column=0, sticky="e", padx=10, pady=5)
        entry_quantidade = ctk.CTkEntry(win)
        entry_quantidade.grid(row=3, column=1, padx=10, pady=5)

        def salvar():
            inserirProduto(
                entry_nome.get(),
                entry_descricao.get(),
                entry_preco.get(),
                entry_quantidade.get()
            )
            messagebox.showinfo("Sucesso", "Produto cadastrado!")
            win.destroy()

        # Botão centralizado
        ctk.CTkButton(
            win,
            text="Salvar",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=salvar
        ).grid(row=4, column=0, columnspan=2, pady=15)


    # -------------------- LISTAR --------------------
    def janela_listar(self):
        win = tk.Toplevel()
        win.title("Lista de Produtos")
        win.geometry("400x300")

        produtos = listarProdutos()  # Pega a lista de produtos do CRUD

        text_lista = tk.Text(win, width=50, height=15)
        text_lista.pack(pady=10, padx=10)

        if produtos:
            for p in produtos:
                text_lista.insert(
                    tk.END,
                    f"ID: {p[0]}\n"
                    f"Nome: {p[1]}\n"
                    f"Descrição: {p[2]}\n"
                    f"Preço: {p[3]}\n"
                    f"Quantidade: {p[4]}\n"
                    f"----------------------\n"
                )
        else:
            text_lista.insert(tk.END, "Nenhum produto cadastrado.")


    # -------------------- ATUALIZAR --------------------
    def janela_atualizar(self):
        id_input = simpledialog.askstring("Atualizar Produto", "Digite o ID do produto:")
        if not id_input:
            return

        try:
            id_lista = int(id_input)
        except ValueError:
            messagebox.showerror("Erro", "ID inválido!")
            return

        # Buscar produto atual na lista
        produtos = listarProdutos()
        produto_atual = None
        for p in produtos:
            if p[0] == id_lista:
                produto_atual = p
                break

        if not produto_atual:
            messagebox.showerror("Erro", "Produto não encontrado!")
            return

        win = ctk.CTkToplevel(self.root)
        win.title("Atualizar Produto")
        win.geometry("350x250")

        # Labels e Entrys
        ctk.CTkLabel(win, text="Nome:").grid(row=0, column=0, sticky="e", padx=10, pady=5)
        entry_nome = ctk.CTkEntry(win)
        entry_nome.grid(row=0, column=1, padx=10, pady=5)
        entry_nome.insert(0, produto_atual[1])

        ctk.CTkLabel(win, text="Descrição:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        entry_descricao = ctk.CTkEntry(win)
        entry_descricao.grid(row=1, column=1, padx=10, pady=5)
        entry_descricao.insert(0, produto_atual[2])

        ctk.CTkLabel(win, text="Preço:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        entry_preco = ctk.CTkEntry(win)
        entry_preco.grid(row=2, column=1, padx=10, pady=5)
        entry_preco.insert(0, produto_atual[3])

        ctk.CTkLabel(win, text="Quantidade:").grid(row=3, column=0, sticky="e", padx=10, pady=5)
        entry_quantidade = ctk.CTkEntry(win)
        entry_quantidade.grid(row=3, column=1, padx=10, pady=5)
        entry_quantidade.insert(0, produto_atual[4])

        # Função para atualizar
        def atualizar_btn():
            nome = entry_nome.get() if entry_nome.get() else produto_atual[1]
            descricao = entry_descricao.get() if entry_descricao.get() else produto_atual[2]
            preco = entry_preco.get() if entry_preco.get() else produto_atual[3]
            quantidade = entry_quantidade.get() if entry_quantidade.get() else produto_atual[4]

            atualizarProduto(id_lista, nome, descricao, preco, quantidade)
            messagebox.showinfo("Sucesso", "Produto atualizado!")
            win.destroy()

        ctk.CTkButton(
            win,
            text="Salvar Alterações",
            font=("Poppins", 14),
            width=150,
            corner_radius=15,
            fg_color="#FFA500",
            hover_color="#FF8C00",
            command=atualizar_btn
        ).grid(row=4, column=0, columnspan=2, pady=15)


    # -------------------- DELETAR --------------------
    def janela_deletar(self):
        id_input = simpledialog.askstring("Deletar Produto", "Digite o ID do produto:")
        if not id_input:
            return

        try:
            id_lista = int(id_input)
        except ValueError:
            messagebox.showerror("Erro", "ID inválido!")
            return

        deletarProduto(id_lista)
        messagebox.showinfo("Sucesso", "Produto deletado com sucesso!!")


# -------------------- SPLASH SCREEN --------------------
def mostrar_splash():
    splash = ctk.CTk()
    splash.geometry("400x350")

    # Carregar imagem
    logo_img = ctk.CTkImage(Image.open("imagem.png"), size=(400, 350))
    splash_label = ctk.CTkLabel(splash, image=logo_img, text="")
    splash_label.pack(expand=True)

    # Após 3 segundos, fecha splash e abre sistema
    def abrir_sistema():
        splash.destroy()
        root = ctk.CTk()
        app = SistemaTK(root)
        root.mainloop()

    splash.after(5000, abrir_sistema)
    splash.mainloop()


if __name__ == "__main__":
    mostrar_splash()

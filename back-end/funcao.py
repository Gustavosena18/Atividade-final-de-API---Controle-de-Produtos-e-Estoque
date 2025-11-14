from conexao import conector

def criar_tabela():
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                id SERIAL PRIMARY PRIMARY KEY,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL
                preco REAL NOT NULL,
                quantidade INTEGER 
                )
            """)
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao criar a tabela {erro}")
        finally:
            cursor.close()
            conexao.commit()

def cadastrar_produtos(nome,origem,valor,):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
              "INSERT INTO filmes(nome,origem,valor)VALUES(%s,%s,%s,%s)",
              (nome,origem,valor)
              )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao cadastrar o filme {erro}")
        finally:
            cursor.close()
            conexao.commit()
        



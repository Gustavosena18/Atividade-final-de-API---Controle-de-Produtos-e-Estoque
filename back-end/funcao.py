from conexao import conector

def criar_tabela():
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                id SERIAL PRIMARY KEY,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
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

def cadastrar_produtos(nome,categoria,valor,nota):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
              "INSERT INTO produtos(nome,categoria,valor,nota)VALUES(%s,%s,%s,%s)",
              (nome,categoria,valor,nota)
              )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao cadastrar o filme {erro}")
        finally:
            cursor.close()
            conexao.commit()

def listar_produtos():
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "SELECT*FROM produtos ORDER BY id"
                )
            return cursor.fetchall()
        except Exception as erro:
            print(f"Erro ao listar os produtos {erro}")
            return []
        finally:
            cursor.close()
            conexao.close()

print(f"listar produtos{listar_produtos()}")
produtos = listar_produtos()
for i in produtos:
    print(i)

def atualizar_produtos(id_produtos,nova_nota):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
                "UPDATE produtos SET nota = %s WHERE id = %s",(nova_nota, id_produtos)
                )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao atualizar o produtos {erro}")
        finally:
            cursor.close()
            conexao.commit()

def deletar_produtos(id_produtos):
    conexao, cursor = conector()
    if conexao:
        try:
            cursor.execute(
            "DELETE FROM produtos WHERE id = %s",(id_produtos,)
            )
            conexao.commit()
        except Exception as erro:
            print(f"Erro ao deletar o produtos {erro}")
        finally:
            cursor.close()
            conexao.commit()







from fastapi import FastAPI
import funcao

app = FastAPI(title="Gerenciador de produtos")

@app.get("/")
def home():
    return{"mensagem": "Bem vindo ao gerenciador de produtos"}

@app.post("/produtos")
def cadastrar_produtos(nome: str, categoria: str, nota: int, valor: int):
    funcao.cadastrar_produtos(nome,nota,categoria,valor)
    return{"200": "Cadastrado com sucesso"}

@app.get("/produtos")
def listar_produtos():
    produtos = funcao.listar_produtos()
    lista = []
    for linha in produtos:
        lista.append(
            {
            "id": linha[0],
            "nome": linha[1],
            "categoria": linha[2],
            "nota": linha[3],
            "valor": linha[4]
            }
        )
    return{"produtos": lista}


@app.delete("/produtos/{id_produtos}")
def deletar_produtos(id_produtos: int):
    produtos = funcao.deletar_produtos(id_produtos)
    if produtos:
        funcao.deletar_produtos(id_produtos)
        return {"mensagem": "produtos atualizador com sucesso"}
    else:
        return{"Erro": "produtos nao encontrado"}
    
@app.put("/produtos/{id_produtos}")
def atualizar_produtos(id_produtos: int, nova_nota: int):
    produtos = funcao.atualizar_produtos(id_produtos, nova_nota)
    if produtos:
        funcao.atualizar_produtos(id_produtos, nova_nota)
        return{"mesagem": "produto atualizado com sucesso"}
    else:
        return{"erro": "produto nao encontrado"}   


from flask import Flask, jsonify, request

app = Flask(__name__)
 
filmes = [
    {
        'id': 1,
        'titulo': 'Coraline',
        'autor': 'Henry Selick'
    },
    {
        'id': 2,
        'titulo': 'Noiva cadaver',
        'autor': 'Tim Burton'
    },
    {
        'id': 3,
        'titulo': 'Paranorman',
        'autor': 'Chris Butler'
    }
]

#Consultar(todos)
@app.route('/filmes',methods=['GET'])
def obter_filme():
    return jsonify(filmes)
#Consultar(ID)
@app.route('/filmes/<int:id>', methods=['GET'])
def obter_filme_por_id(id):
    for filme in filmes:
        if filme.get('id') == id:
            return jsonify(filmes)

#Editar
@app.route('/filmes/<int:id>', methods=['PUT'])
def editar_filme_por_id(id):
    filme_alterado = request.get_json()
    for indice, filme in enumerate(filmes):
        if filme.get('id') == id:
            filmes[indice].update(filme_alterado)
            return jsonify(filmes[indice])
#Criar     
@app.route('/filmes', methods=['POST'])   
def incluir_novo_filme():
    novo_filme = request.get_json()
    filmes.append(novo_filme)
    return jsonify(filmes)

#Excluir
@app.route('/filmes/<int:id>', methods=['DELETE'])
def excluir_filme(id):
    for indice, filme in enumerate(filmes):
        if filme.get('id') == id:
            del filmes[indice]

    return jsonify(filmes)

app.run(port=5000,host='localhost',debug=True)
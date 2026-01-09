## Sobre

Pokévote é um demo simples de Flask. Usuários podem votar nos seus monstrinhos favoritos e depois
ver um ranking com todos os votos enviados. 

Os votos são armazenados na memória ativa do processo e perdidos ao reiniciar o servidor, 
e não há restrição de quantas vezes um usuário pode votar.

## Setup

- Clone o repositório para a sua maquina.

- Navegue à pasta do projeto e instale as bibliotecas necessárias:
```shell
pip install -r requirements.txt
```

- Execute o servidor de desenvolvimento em python:
```shell
python app.py
```

O servidor deve abrir no endereço http://localhost:5000
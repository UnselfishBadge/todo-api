# API simples de tarefas

Uma API pequena feita com FastAPI para criar e organizar tarefas. Os dados ficam na memória: se o servidor for encerrado ou reiniciado, as tarefas são apagadas.

## 1. Preparar o ambiente

É necessário ter Python 3.10 ou mais recente. No terminal, entre nesta pasta e crie um ambiente virtual:

```powershell
python -m venv .venv
```

Ative o ambiente no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No macOS ou Linux, use:

```bash
source .venv/bin/activate
```

## 2. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` lista o FastAPI, que define a API, o Pydantic 2, que valida os dados, e o Uvicorn, que executa o servidor.

## 3. Iniciar o servidor

```powershell
python -m uvicorn main:app --reload
```

O servidor ficará disponível em `http://127.0.0.1:8000`. A opção `--reload` reinicia o servidor quando o código muda, o que ajuda durante o desenvolvimento.

Abra `http://127.0.0.1:8000/docs` no navegador para testar as rotas numa página interativa criada pelo FastAPI.

## Rotas disponíveis

| Método | Caminho | O que faz |
|---|---|---|
| `POST` | `/tasks` | Cria uma tarefa |
| `GET` | `/tasks` | Lista todas as tarefas |
| `GET` | `/tasks/{task_id}` | Busca uma tarefa pelo ID |
| `PUT` | `/tasks/{task_id}` | Substitui os dados de uma tarefa |
| `DELETE` | `/tasks/{task_id}` | Apaga uma tarefa |

Uma tarefa tem estes campos:

- `title`: texto obrigatório e não vazio.
- `description`: texto opcional; começa como uma string vazia.
- `completed`: indica se a tarefa foi concluída; começa como `false`.
- `id`: número criado automaticamente pela API.

## Exemplo rápido no PowerShell

Com o servidor rodando, abra outro terminal PowerShell e crie uma tarefa:

```powershell
$task = Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:8000/tasks `
  -ContentType "application/json" `
  -Body '{"title":"Estudar FastAPI","description":"Ler a documentação","completed":false}'
$task
```

Liste as tarefas:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/tasks
```

Atualize a tarefa usando o ID retornado ao criá-la. Como a rota usa `PUT`, envie todos os campos que deseja manter:

```powershell
$id = $task.id
Invoke-RestMethod -Method Put `
  -Uri "http://127.0.0.1:8000/tasks/$id" `
  -ContentType "application/json" `
  -Body '{"title":"Estudar FastAPI","description":"Concluído","completed":true}'
```

Apague a tarefa:

```powershell
Invoke-RestMethod -Method Delete -Uri "http://127.0.0.1:8000/tasks/$id"
```

IDs que não existem retornam o status `404`. Dados inválidos, como um título vazio, são rejeitados pelo FastAPI.

## Como o código está organizado

1. **Modelos (`TaskInput` e `Task`)**: descrevem os dados recebidos e a tarefa completa. O FastAPI também usa esses modelos para validar o JSON.
2. **Armazenamento (`tasks`)**: é um dicionário em memória, onde o ID é a chave e a tarefa é o valor. `count` gera IDs crescentes.
3. **Rotas**: cada função marcada com `@app` responde a um método HTTP e a um caminho. Elas criam, leem, substituem ou removem itens do dicionário.
4. **Respostas de erro**: ao procurar ou alterar uma tarefa inexistente, a API responde com `404 Not Found`.

Este armazenamento é adequado para aprender e testar, mas não para guardar dados importantes: tudo desaparece quando o processo termina.

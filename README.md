<<<<<<< HEAD
# b2bflow Challenge — Estágio Python

Projeto do desafio técnico da b2bflow: lê contatos do **Supabase** e envia mensagens personalizadas via **Z-API** (WhatsApp).

---

## Como funciona

1. Busca até 3 contatos cadastrados na tabela `contatos` do Supabase
2. Para cada contato, envia via Z-API a mensagem:
   > *"Olá, \<nome_contato\> tudo bem com você?"*

---

## Setup do Supabase

1. Crie uma conta gratuita em [supabase.com](https://supabase.com)
2. Crie um novo projeto
3. No menu lateral, acesse **Table Editor → New Table**
4. Crie a tabela `contatos` com as colunas:

| Coluna    | Tipo   | Obrigatório |
|-----------|--------|-------------|
| id        | int8   | ✅ (PK, auto) |
| nome      | text   | ✅           |
| telefone  | text   | ✅           |

5. Insira até 3 contatos de teste pelo Table Editor
   - O telefone deve estar no formato internacional: `5511999999999`
6. Vá em **Project Settings → API** e copie:
   - `Project URL` → `SUPABASE_URL`
   - `anon public` key → `SUPABASE_KEY`

---

## Setup da Z-API

1. Crie uma conta gratuita em [z-api.io](https://z-api.io)
2. Crie uma instância e conecte seu WhatsApp via QR Code
3. No painel da instância, copie:
   - **Instance ID** → `ZAPI_INSTANCE_ID`
   - **Token** → `ZAPI_TOKEN`
   - **Client Token** (no topo da página) → `ZAPI_CLIENT_TOKEN`

---

## Variáveis de ambiente

Copie o arquivo de exemplo e preencha com seus dados:

```bash
cp .env.example .env
```

Edite o `.env`:

```env
SUPABASE_URL=https://xxxxxxxxxxxxxxxxxxx.supabase.co
SUPABASE_KEY=sua_chave_anon_publica_aqui

ZAPI_INSTANCE_ID=seu_instance_id_aqui
ZAPI_TOKEN=seu_token_aqui
ZAPI_CLIENT_TOKEN=seu_client_token_aqui
```

> ⚠️ O arquivo `.env` está no `.gitignore` e **nunca será enviado ao GitHub**.

---

## Como rodar

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/b2bflow-challenge.git
cd b2bflow-challenge

# 2. Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure o .env (veja seção acima)

# 5. Execute
python main.py
```

---

## Exemplo de saída esperada

```
2025-01-01 10:00:00 [INFO] === Iniciando envio de mensagens b2bflow ===
2025-01-01 10:00:00 [INFO] Buscando contatos no Supabase...
2025-01-01 10:00:01 [INFO] 3 contato(s) encontrado(s).
2025-01-01 10:00:01 [INFO] Enviando mensagem para João (5511999990001)...
2025-01-01 10:00:02 [INFO] ✅ Mensagem enviada com sucesso para João!
2025-01-01 10:00:02 [INFO] Enviando mensagem para Maria (5511999990002)...
2025-01-01 10:00:03 [INFO] ✅ Mensagem enviada com sucesso para Maria!
2025-01-01 10:00:03 [INFO] Enviando mensagem para Pedro (5511999990003)...
2025-01-01 10:00:04 [INFO] ✅ Mensagem enviada com sucesso para Pedro!
2025-01-01 10:00:04 [INFO] === Resumo ===
2025-01-01 10:00:04 [INFO] ✅ Mensagens enviadas: 3
2025-01-01 10:00:04 [INFO] ❌ Falhas: 0
```

---

## Stack utilizada

- **Python 3.11+**
- **Supabase** — banco de dados e contatos
- **Z-API** — envio de mensagens via WhatsApp
- **python-dotenv** — gerenciamento de variáveis de ambiente
- **requests** — chamadas HTTP para a Z-API
=======
# b2bflow-challenge
>>>>>>> 1243b34ab3d49a841b169f4c4cce29cb24ae1152

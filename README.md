# KODIE — Classificador inteligente de mensagens

Projeto Integrador | IA e Automação e Agentes

## 1. Apresentação da ideia
Uma pequena empresa recebe diariamente mensagens de clientes que precisam ser lidas e organizadas. A proposta é reduzir o trabalho manual de triagem com uma solução simples de inteligência artificial e automação.

## 2. Problema escolhido
Caso 4.1 — Classificação de Mensagens. O sistema identifica a intenção predominante de cada mensagem: dúvida, reclamação ou solicitação.

## 3. Solução proposta
Uma API desenvolvida com FastAPI utiliza o modelo GPT-OSS-20B por meio da Groq API para classificar mensagens e apresentar uma justificativa em JSON. O n8n recebe a mensagem, chama a API, define o setor responsável e retorna os dados processados. O encaminhamento é lógico: não há envio real a e-mails ou sistemas de atendimento.

## 4. Tecnologias utilizadas
Python, FastAPI, Uvicorn, Pydantic, python-dotenv, Groq SDK, GPT-OSS-20B (`openai/gpt-oss-20b`), n8n, JavaScript, JSON, Git e GitHub Codespaces. O ambiente de teste utilizou n8n 2.49.7 e Groq SDK 1.7.0.

## 5. Funcionamento do sistema
```mermaid
flowchart LR
    A[Receber mensagem] --> B[Classificar com IA]
    B --> C[Definir setor]
    C --> D[Responder]
    B <--> E[FastAPI e Groq]
```

- **Receber mensagem:** Webhook POST com caminho `kodie`.
- **Classificar com IA:** HTTP Request para `http://127.0.0.1:8000/classificar`. A API valida a entrada e a saída e utiliza um prompt estruturado.
- **Definir setor:** código JavaScript associa a categoria ao setor de destino.
- **Responder:** retorna o primeiro item recebido em JSON.

| Categoria | Setor de destino |
|---|---|
| DUVIDA | Atendimento |
| RECLAMACAO | Ouvidoria |
| SOLICITACAO | Operações |

## 6. Como executar (GitHub Codespaces)
1. Abra este repositório em um Codespace.
2. Instale as dependências:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Obtenha uma chave em https://console.groq.com/keys. Se ainda não existir um arquivo `.env`, crie-o com `cp .env.example .env`. Preencha `GROQ_API_KEY` nesse arquivo sem publicar a chave. Não sobrescreva uma configuração existente.
4. Inicie a API no primeiro terminal:
   ```bash
   python -m uvicorn main:app --host 0.0.0.0 --port 8000
   ```
5. Abra a porta 8000 (privada) na aba Ports e acrescente `/docs` ao endereço encaminhado. Teste `POST /classificar` com um JSON contendo o campo `mensagem`.
6. Em outro terminal, utilize uma versão Node.js compatível com n8n e inicie a versão utilizada nos testes:
   ```bash
   npx --yes n8n@2.49.7
   ```
7. Abra a porta 5678 (privada) na aba Ports. Configure a conta local se necessário. Importe `kodie.json` no editor n8n pela opção **Import from File**.
8. No editor, clique em **Execute workflow** para aguardar o evento. Em um terceiro terminal, execute:
   ```bash
   curl -X POST http://127.0.0.1:5678/webhook-test/kodie -H "Content-Type: application/json" -d '{"mensagem":"Meu pedido ainda nao chegou e estou insatisfeito."}'
   ```
   Alternativamente, execute `python testar.py` e informe a mensagem.
9. Repita **Execute workflow** antes de cada novo envio em modo de teste. Mantenha os dois servidores ativos. Não é necessário publicar o webhook na internet para os testes locais.

Exemplo de resposta:
```json
{
  "categoria": "RECLAMACAO",
  "justificativa": "O cliente expressa insatisfação por não receber o pedido.",
  "setor_destino": "Ouvidoria"
}
```

## 7. Resultados dos testes
Testes realizados em 26/11/2026:

| Mensagem | Categoria observada | Setor observado | Resultado |
|---|---|---|---|
| Meu pedido ainda nao chegou e estou insatisfeito. | RECLAMACAO | Ouvidoria | Sucesso |
| Qual e o horario de atendimento da empresa? | DUVIDA | Atendimento | Sucesso |
| Gostaria de alterar meu endereco de entrega. | SOLICITACAO | Operações | Sucesso |

A API também retornou HTTP 200 no teste pelo Swagger UI. A execução de reclamação apresentou os quatro nodes com indicação de sucesso. Os demais resultados foram observados no node Definir setor. Os três exemplos demonstram o funcionamento do protótipo, sem constituir uma medição de acurácia geral.

## 8. Documentação visual
[Documentação visual e evidências dos testes (PDF)](Documentacao_KODIE.pdf) — dez capturas de tela reais, com explicação do fluxo, configuração dos quatro nodes e resultados.

O arquivo [kodie.json](kodie.json) contém o fluxo original importado e utilizado nos testes. Não foi necessária alteração dos parâmetros durante a execução. Uma nova exportação do editor após os testes não foi realizada.

## 9. Limitações e segurança
O modelo pode cometer erros em mensagens ambíguas. O setor indicado é apenas um encaminhamento lógico; não há envio externo nem integração com sistemas reais. Utilize dados fictícios, mantenha as portas privadas e não publique o arquivo `.env` nem chaves de API. O projeto não possui interface web própria, banco de dados ou Docker, que não são obrigatórios neste desafio.

## Referências técnicas
- https://console.groq.com/docs/overview
- https://docs.n8n.io/
- https://fastapi.tiangolo.com/

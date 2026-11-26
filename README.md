# KODIE — Classificador inteligente de mensagens

## 1. Apresentação da ideia
Uma pequena empresa recebe mensagens de clientes que precisam ser analisadas e organizadas. A proposta é reduzir o trabalho manual de triagem.

## 2. Problema escolhido
Caso 4.1 — Classificação de Mensagens. As mensagens são classificadas em dúvida, reclamação ou solicitação.

## 3. Solução proposta
Uma API FastAPI utiliza Gemini para interpretar mensagens e devolver uma categoria e justificativa em JSON. O n8n determina automaticamente o setor de destino e retorna o resultado. O encaminhamento é lógico: não há envio real de e-mail ou integração com sistemas de atendimento.

## 4. Tecnologias utilizadas
Python, FastAPI, Uvicorn, Pydantic, Gemini API, n8n, JSON e GitHub.

## 5. Funcionamento do sistema
Webhook → HTTP Request (FastAPI/Gemini) → Code (definição do setor) → Respond to Webhook.

- DUVIDA: Atendimento.
- RECLAMACAO: Ouvidoria.
- SOLICITACAO: Operações.

A IA pode cometer erros; casos ambíguos precisam de revisão humana. Utilize mensagens fictícias sem dados pessoais.

## 6. Como executar (GitHub Codespaces)
1. Abra o repositório em um Codespace.
2. No terminal: `python -m pip install -r requirements.txt`.
3. Execute `cp .env.example .env` e configure a chave Gemini no arquivo `.env`. Confira o modelo disponível no Google AI Studio. Nunca publique a chave.
4. Execute `python -m uvicorn main:app --host 0.0.0.0 --port 8000`.
5. Na aba Ports, abra a porta 8000 (privada) no navegador e acrescente `/docs`. Teste POST /classificar.
6. Em outro terminal, confira `node --version` e execute `npx --yes n8n`. Use uma versão Node compatível com n8n (ex.: 22).
7. Abra a porta 5678 (privada). Crie a conta local do n8n se solicitado. Importe `workflows/kodie.json` pelo menu Import from File.
8. No Webhook, clique em Listen for test event. Em outro terminal, execute `python testar.py` e digite uma mensagem. Repita o modo de teste antes de cada envio.
9. Salve o workflow e exporte o JSON final para a pasta workflows.

## 7. Testes sugeridos
- Qual é o horário de atendimento? — DUVIDA.
- Meu pedido ainda não chegou. — RECLAMACAO.
- Gostaria de cancelar meu pedido. — SOLICITACAO.

## 8. Documentação visual
Pendente de execução real. Adicione em `docs/screenshots/` os prints do fluxo completo, execução bem-sucedida, configuração interna de cada um dos quatro nodes e resultados de cada etapa. Insira as imagens e respectivas descrições aqui antes da entrega. Não exponha credenciais.

## Referências técnicas
- https://ai.google.dev/gemini-api/docs/structured-output
- https://docs.n8n.io/
- https://fastapi.tiangolo.com/

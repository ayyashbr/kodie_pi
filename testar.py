import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
mensagem = input('Digite a mensagem do cliente: ')
req = Request('http://127.0.0.1:5678/webhook-test/kodie', data=json.dumps({'mensagem': mensagem}).encode(), headers={'Content-Type':'application/json'}, method='POST')
try:
    with urlopen(req, timeout=120) as r:
        print(json.dumps(json.load(r), ensure_ascii=False, indent=2))
except HTTPError as e:
    print('Erro HTTP:', e.code, e.read().decode())
except URLError as e:
    print('Verifique se o n8n está rodando:', e.reason)

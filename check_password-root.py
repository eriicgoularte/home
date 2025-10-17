#!/usr/bin/env python3

import subprocess
import requests
from datetime import datetime

# ConfiguraÃ§Ãµes da API do Zabbix
ZABBIX_API_URL = "https://app.imsnetwork.com.br/api_jsonrpc.php"
ZABBIX_TOKEN = "02c3f76c54080a099b48b951154b81a8d2a1a10ffc69e2222585aff709b5efe9"
MACRO_GLOBAL_ID = "21"

# FunÃ§Ã£o para atualizar a macro global
def update_global_macro(value):
    headers = {
        "Content-Type": "application/json-rpc"
    }
    payload = {
        "jsonrpc": "2.0",
        "method": "usermacro.updateglobal",
        "params": {
            "globalmacroid": MACRO_GLOBAL_ID,
            "value": value
        },
        "auth": ZABBIX_TOKEN,
        "id": 1
    }

    response = requests.post(ZABBIX_API_URL, json=payload, headers=headers)

    if response.status_code == 200:
        result = response.json()
        if "result" in result:
            print("Macro global atualizada com sucesso.")
        else:
            print(f"Erro na resposta da API: {result}")
    else:
        print(f"Erro ao enviar para a API do Zabbix: {response.status_code} - {response.text}")

# Comando para verificar a data de expiraÃ§Ã£o da senha
command = "chage -l root | grep 'Password expires' | awk -F: '{print $2}'"
expiration_date_str = subprocess.getoutput(command).strip()

# Converter a data de expiraÃ§Ã£o para um objeto datetime
expiration_date = datetime.strptime(expiration_date_str, "%b %d, %Y")
today = datetime.now()
days_until_expiration = (expiration_date - today).days

# Verificar se a senha expira em <= 10 dias
if days_until_expiration <= 10:
    message = f"A senha do root expirarÃ¡ em {days_until_expiration} dias, em {expiration_date.strftime('%d/%m/%Y')}."
    print(f"Alerta gerado: {message}")
    update_global_macro(message)
else:
    print(f"A senha do root expira em mais de 10 dias ({days_until_expiration} dias restantes).")
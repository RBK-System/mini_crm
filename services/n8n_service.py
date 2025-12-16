import requests

N8N_WEBHOOK_URL = "https://rkautomate.discloud.app/webhook/crm-client"


def send_client_to_n8n(data: dict) -> bool:
    try:
        response = requests.post(
            N8N_WEBHOOK_URL,
            json=data,
            timeout=5
        )
        return response.status_code == 200
    except Exception as e:
        print("Erro ao enviar para n8n:", e)
        return False

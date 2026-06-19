import os
import logging
import requests
from supabase import create_client, Client
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configuração de logs para acompanhar o que está acontecendo
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


def get_supabase_client() -> Client:
    """Cria e retorna o cliente do Supabase."""
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")

    if not url or not key:
        raise ValueError("SUPABASE_URL e SUPABASE_KEY precisam estar definidos no .env")

    return create_client(url, key)


def buscar_contatos(supabase: Client) -> list[dict]:
    """Busca até 3 contatos cadastrados no Supabase."""
    logger.info("Buscando contatos no Supabase...")

    response = supabase.table("contatos").select("nome, telefone").limit(3).execute()

    if not response.data:
        logger.warning("Nenhum contato encontrado no banco de dados.")
        return []

    logger.info(f"{len(response.data)} contato(s) encontrado(s).")
    return response.data


def enviar_mensagem_zapi(nome: str, telefone: str) -> bool:
    """Envia mensagem personalizada via Z-API para um contato."""
    instance_id = os.getenv("ZAPI_INSTANCE_ID")
    token = os.getenv("ZAPI_TOKEN")
    client_token = os.getenv("ZAPI_CLIENT_TOKEN")

    if not instance_id or not token or not client_token:
        raise ValueError(
            "ZAPI_INSTANCE_ID, ZAPI_TOKEN e ZAPI_CLIENT_TOKEN precisam estar no .env"
        )

    url = f"https://api.z-api.io/instances/{instance_id}/token/{token}/send-text"

    mensagem = f"Olá, {nome} tudo bem com você?"

    payload = {
        "phone": telefone,
        "message": mensagem,
    }

    headers = {
        "Content-Type": "application/json",
        "Client-Token": client_token,
    }

    try:
        logger.info(f"Enviando mensagem para {nome} ({telefone})...")
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        logger.info(f"✅ Mensagem enviada com sucesso para {nome}!")
        return True

    except requests.exceptions.HTTPError as e:
        logger.error(f"❌ Erro HTTP ao enviar para {nome}: {e.response.status_code} - {e.response.text}")
        return False

    except requests.exceptions.ConnectionError:
        logger.error(f"❌ Erro de conexão ao tentar enviar para {nome}. Verifique sua internet.")
        return False

    except requests.exceptions.Timeout:
        logger.error(f"❌ Timeout ao enviar mensagem para {nome}.")
        return False


def main():
    logger.info("=== Iniciando envio de mensagens b2bflow ===")

    try:
        supabase = get_supabase_client()
        contatos = buscar_contatos(supabase)

        if not contatos:
            logger.info("Nenhum contato para processar. Encerrando.")
            return

        enviados = 0
        falhas = 0

        for contato in contatos:
            nome = contato.get("nome", "").strip()
            telefone = contato.get("telefone", "").strip()

            if not nome or not telefone:
                logger.warning(f"Contato com dados incompletos ignorado: {contato}")
                falhas += 1
                continue

            sucesso = enviar_mensagem_zapi(nome, telefone)
            if sucesso:
                enviados += 1
            else:
                falhas += 1

        logger.info("=== Resumo ===")
        logger.info(f"✅ Mensagens enviadas: {enviados}")
        logger.info(f"❌ Falhas: {falhas}")

    except ValueError as e:
        logger.error(f"Erro de configuração: {e}")
    except Exception as e:
        logger.error(f"Erro inesperado: {e}")


if __name__ == "__main__":
    main()

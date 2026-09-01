#!/usr/bin/env python3
"""
Telegram Bot Polling Script
Runs continuously checking for new messages every 10 seconds
"""

import requests
import json
import time
from datetime import datetime

# Configuration
TOKEN = "8724391656:AAHbVxEkQXcjpC841rG-39Amwl2U6UKgw6I"
CHAT_ID = "5785723348"
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"
POLL_INTERVAL = 10  # seconds
last_update_id = 0

def get_updates():
    """Fetch new updates from Telegram"""
    global last_update_id
    url = f"{BASE_URL}/getUpdates?offset={last_update_id + 1}&timeout=30&limit=100"
    
    try:
        response = requests.get(url, timeout=35)
        data = response.json()
        
        if data.get("ok") and data.get("result"):
            return data["result"]
        return []
    except requests.exceptions.RequestException as e:
        print(f"[{datetime.now().isoformat()}] Network error: {e}")
        return []

def process_update(update):
    """Process a single update/message"""
    global last_update_id
    last_update_id = update["update_id"]
    
    message = update.get("message", {})
    text = message.get("text", "")
    name = message.get("from", {}).get("first_name", "Unknown")
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Nova mensagem de {name}: {text}")
    
    # Echo the message back
    send_message(f"Recebi sua mensagem: '{text}' às {timestamp}")
    return True

def send_message(text):
    """Send a message to the specified chat"""
    url = f"{BASE_URL}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    }
    
    try:
        response = requests.post(url, data=data, timeout=10)
        result = response.json()
        if result.get("ok"):
            print(f"[{datetime.now().isoformat()}] Mensagem enviada com sucesso!")
            return True
        else:
            print(f"[{datetime.now().isoformat()}] Erro ao enviar: {result}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"[{datetime.now().isoformat()}] Erro de rede ao enviar: {e}")
        return False

def main():
    """Main polling loop"""
    print("=" * 60)
    print("🤖 BOT DE TELEGRAM INICIADO - POLLING CONTÍNUO")
    print("=" * 60)
    print(f"Bot: DiiBot (@Diih9bot)")
    print(f"Chat ID alvo: {CHAT_ID}")
    print(f"Intervalo de polling: {POLL_INTERVAL} segundos")
    print(f"Início: {datetime.now().isoformat()}")
    print("=" * 60)
    print("Aguardando mensagens... (Ctrl+C para parar)\n")
    
    # Start with a greeting if this is the first run
    if last_update_id == 0:
        send_message("🤖 Bot conectado! Polling iniciado com sucesso.\n\n"
                     "Envie qualquer mensagem e eu responderei automaticamente.\n"
                     " polling a cada 10 segundos.")
    
    update_count = 0
    while True:
        try:
            updates = get_updates()
            
            if updates:
                for update in updates:
                    process_update(update)
                    update_count += 1
            else:
                # No new messages, just heartbeat
                if update_count % 6 == 0:  # Every minute (at 10s intervals)
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                          f"Polling ativo... (sem novas mensagens)")
            
            time.sleep(POLL_INTERVAL)
            
        except KeyboardInterrupt:
            print("\n\n🛑 Bot interrompido pelo usuário")
            print(f"Total de atualizações processadas: {update_count}")
            break
        except Exception as e:
            print(f"[{datetime.now().isoformat()}] Erro inesperado: {e}")
            time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
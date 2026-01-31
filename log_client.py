import requests
import random
import time
from datetime import datetime
import os
from dotenv import load_dotenv
import jwt
import pandas as pd
from urllib.parse import urljoin

load_dotenv()
# URL de tu servidor
URL = "http://127.0.0.1:8000/logs"

# Token de autorización
# Asegúrate de que este token coincida con el de tu archivo .env

#VALID_TOKENS = os.getenv("VALID_TOKENS_LIST").split(",")
#INVALID_TOKEN = os.getenv("INVALID_TOKEN")

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY no está configurada en el archivo .env")

def generate_jwt(service_name):
    """Genera un JWT válido para un servicio dado."""
    payload = {
        "service_name": service_name,
        "exp": datetime.now().timestamp() + 3600  # Token expira en 1 hora
    }
    # Firma el token usando la clave secreta y el algoritmo HS256
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token  # certifica la identidad del servicio que envia los datos


LOG_LEVELS = ["INFO", "WARNING", "DEBUG"]
ERROR_LEVELS = ["ERROR", "CRITICAL"]


# Lista de mensajes de log
MESSAGES = [
    "La operación se completó exitosamente.",
    "No se pudo conectar a la base de datos.",
    "El usuario ha iniciado sesión.",
    "Se ha detectado un intento de acceso no autorizado.",
    "La configuración del servicio ha sido actualizada."
]
INVALID_MESSAGES = [
    "Error al procesar la solicitud.",
    "El servicio no está disponible temporalmente.",
    "Se ha producido un error inesperado en el sistema.",
    "La validación de datos falló.",
    "El recurso solicitado no fue encontrado."
]

def generate_log_data(is_valid):
    """Genera datos de log con el nivel y mensaje correctos."""
    if is_valid:
        level = random.choice(LOG_LEVELS)
        message = random.choice(MESSAGES)
    else:
        level = random.choice(ERROR_LEVELS)
        message = random.choice(INVALID_MESSAGES)
    return {
        "timestamp": datetime.now().isoformat(),
        "level": level,
        "message": message,
        "service_name": service_name
    }

def send_log_to_server(log_data, token):
    """Envía el log al servidor central."""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }
    try:
        response = requests.post(URL, json=log_data, headers=headers)
        response.raise_for_status() # Lanza un error si la respuesta es un 4xx o 5xx
        print(f"Log enviado exitosamente: {response.json()}")
    except requests.exceptions.HTTPError as err:
        print(f"Error HTTP al enviar el log: {err}")
    except Exception as err:
        print(f"Ocurrió otro error: {err}")

def get_data_from_server(token):
    """
    Realiza una petición GET al servidor para obtener datos de un endpoint específico.
    """

    headers = {
        "Authorization": f"Bearer {token}"
    }

    try:
        response = requests.get(URL, headers=headers)
        response.raise_for_status()
        print(f"Datos recibidos exitosamente .")
        return response.json()

    except requests.exceptions.HTTPError as err:
        print(f"Error HTTP al obtener datos: {err}")
        return None
    except Exception as err:
        print(f"Ocurrió otro error: {err}")
        return None

# Bucle principal para simular la generación de logs
if __name__ == "__main__":

    peticion = input("Quieres hacer una peticion GET o POST - g/p: ").lower()
    if peticion == "p":
        print("Iniciando el cliente de logs simulado...")
        for _ in range(10):
            # Genera un JWT válido
            service_name = "simulated_service_" + str(random.randint(1, 5))
            valid_token = generate_jwt(service_name)
            
            # Simula un token inválido (cambiando una parte para romper la firma)
            invalid_token = valid_token + "a" 
            
            # Elige qué token usar
            token_to_use = valid_token
            is_valid = True
            
            # Simula un token inválido con un 20% de probabilidad
            if random.random() < 0.20:
                token_to_use = invalid_token
                is_valid = False

            log = generate_log_data(is_valid=is_valid)
            send_log_to_server(log, token_to_use)
            # Espera un tiempo aleatorio antes de enviar el siguiente log

            time.sleep(random.uniform(1, 3))  # Espera entre 1 y 3 segundos antes de enviar el siguiente log

        print("Envio de logs finalizado.")
    else:
        print("Iniciando la peticion GET para obtener logs...")
        # Genera un JWT válido para la petición GET
        service_name = "simulated_service_" + str(random.randint(1, 5))
        valid_token = generate_jwt(service_name)
        try:
            data = get_data_from_server(valid_token)
            if data:
                pd.set_option('display.max_columns', None)
                df = pd.DataFrame(data)
                print(f"Recibiendo datos de la base de datos.")
                print(df)
            else:
                print("No se recibieron datos o hubo un error en la respuesta.")
        except requests.exceptions.HTTPError as err:
            print(f"Error HTTP al hacer la peticion GET: {err}")
        except Exception as err:
            print(f"Ocurrió otro error: {err}")
    
        print("Simulacion de logs finalizada con exito.")

    #uvicorn app:app --reload
        


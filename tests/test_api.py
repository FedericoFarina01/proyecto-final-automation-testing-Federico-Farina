# x-api-key: pub_5bca5ffc8772df976fcf8970168a1ad219ad499c472afbba2f27085fa4b4ef7d

import requests
import pytest_check as check
from utils.logger import logger

def test_obtener_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    logger.info("Iniciando prueba de obtencion de usuario")
    logger.info(f"GET {url}")
    response = requests.get(url,headers=headers)
    logger.info(f"Status code recibido: {response.status_code}")

    # NIVEL 1: STATUS CODE
    codigo = response.status_code
    assert codigo == 200

    # NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3: ESTRUCTURA
    data = response.json()

    assert isinstance(data,dict) # Validar que el contenido sea un diccionario
    assert "data" in data
    assert isinstance(data["data"],dict)

    assert "id" in data["data"]
    assert "email" in data["data"]
    assert "first_name" in data["data"]
    assert "last_name" in data["data"]

    # NIVEL 4: CONTENIDO
    assert data["data"]["id"] == 2
    assert data["data"]["email"] == "janet.weaver@reqres.in"

    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    logger.info("Usuario obtenido y validado correctamente")


def test_crear_usuario(base_url,headers):
    url = f"{base_url}/users/"

    usuario = {
        "email":"jose.montezuma@bue.edu.ar",
        "first_name":"Jose",
        "last_name":"Montezuma",
        "job":"Instructor"
    }

    logger.info("Iniciando prueba de creacion de usuario")
    logger.info(f"POST {url}")
    response = requests.post(url,headers=headers,json=usuario)
    logger.info(f"Status code recibido: {response.status_code}")

    # NIVEL 1
    assert response.status_code == 201

    # NIVEL 2
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3
    data = response.json()
    check.is_in("email",data) #assert "email" in data
    check.is_in("first_name",data) #assert "first_name" in data
    check.is_in("last_name",data) #assert "last_name" in data
    check.is_in("id",data) #assert "id" in data

    # NIVEL 4
    check.equal(data["email"],usuario["email"]) # assert data["email"] == usuario["email"]
    check.equal(data["first_name"],usuario["first_name"]) # assert data["first_name"] == usuario["first_name"]

    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    logger.info("Usuario creado y validado correctamente")

def test_actualizar_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    datos_actualizacion = {
        "email":"martin.gomez92@gmail.com",
        "first_name":"Martin",
        "last_name":"Gomez"
    }

    logger.info("Iniciando prueba de actualizacion de usuario")
    logger.info(f"PUT {url}")
    response = requests.put(url,headers=headers,json=datos_actualizacion)
    logger.info(f"Status code recibido: {response.status_code}")

    # NIVEL 1: STATUS CODE
    assert response.status_code == 200

    # NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3: ESTRUCTURA
    data = response.json()
    assert isinstance(data,dict)
    assert "email" in data
    assert "first_name" in data
    assert "last_name" in data
    assert "updatedAt" in data

    # NIVEL 4: CONTENIDO
    check.equal(data["email"],datos_actualizacion["email"])
    check.equal(data["first_name"],datos_actualizacion["first_name"])
    check.equal(data["last_name"],datos_actualizacion["last_name"])

    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    logger.info("Usuario actualizado y validado correctamente")

def test_login_fallido(base_url,headers):
    url = f"{base_url}/login"

    logger.info("Iniciando prueba de login fallido")
    logger.info(f"POST {url}")
    response = requests.post(url,headers=headers,json={"email": "sofia.fernandez88@gmail.com"})
    logger.info(f"Status code recibido: {response.status_code}")

    # NIVEL 1: STATUS CODE
    assert response.status_code == 400

    # NIVEL 2: HEADERS
    assert "application/json" in response.headers["Content-Type"]

    # NIVEL 3: CUERPO
    data = response.json()
    assert "error" in data
    assert "Missing password" in data["error"]

    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    logger.info("Error de login validado correctamente")

def test_encadenamiento_crear_y_obtener():
    url = "https://api.restful-api.dev/objects"

    producto = {
        "name":"Sauce Labs Backpack",
        "data":{"price":29.99,"category":"Mochilas"}
    }

    logger.info("Iniciando prueba de encadenamiento crear y obtener")
    logger.info(f"POST {url}")
    respuesta_creacion = requests.post(url,json=producto)
    logger.info(f"Status code recibido: {respuesta_creacion.status_code}")
    assert respuesta_creacion.status_code == 200

    producto_creado = respuesta_creacion.json()
    assert "id" in producto_creado
    producto_id = producto_creado["id"]
    logger.info(f"Id del producto creado: {producto_id}")

    try:
        logger.info(f"GET {url}/{producto_id}")
        respuesta_obtencion = requests.get(f"{url}/{producto_id}")
        logger.info(f"Status code recibido: {respuesta_obtencion.status_code}")
        assert respuesta_obtencion.status_code == 200

        producto_obtenido = respuesta_obtencion.json()
        check.equal(producto_obtenido["id"],producto_id)
        check.equal(producto_obtenido["name"],producto["name"])
        check.equal(producto_obtenido["data"]["price"],producto["data"]["price"])
        logger.info("Producto creado y obtenido correctamente")
    finally:
        requests.delete(f"{url}/{producto_id}")
        logger.info(f"Producto eliminado: {producto_id}")

def test_eliminar_usuario(base_url,headers):
    url = f"{base_url}/users/2"
    
    logger.info("Iniciando prueba de eliminacion de usuario")
    logger.info(f"DELETE {url}")
    response = requests.delete(url,headers=headers)
    logger.info(f"Status code recibido: {response.status_code}")
    
    # NIVEL 1: STATUS CODE
    assert response.status_code == 204
    
    # NIVEL 2: HEADERS
    assert "Content-Type" not in response.headers
    
    # NIVEL 3 Y 4: ESTRUCTURA Y CONTENIDO
    assert len(response.content) == 0
    
    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2
    logger.info("Usuario eliminado correctamente")

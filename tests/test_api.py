# x-api-key: pub_5bca5ffc8772df976fcf8970168a1ad219ad499c472afbba2f27085fa4b4ef7d

import requests
import pytest_check as check

def test_obtener_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    response = requests.get(url,headers=headers)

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


def test_crear_usuario(base_url,headers):
    url = f"{base_url}/users/"

    usuario = {
        "email":"jose.montezuma@bue.edu.ar",
        "first_name":"Jose",
        "last_name":"Montezuma",
        "job":"Instructor"
    }

    response = requests.post(url,headers=headers,json=usuario)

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

def test_actualizar_usuario(base_url,headers):
    url = f"{base_url}/users/2"

    datos_actualizacion = {
        "email":"martin.gomez92@gmail.com",
        "first_name":"Martin",
        "last_name":"Gomez"
    }

    response = requests.put(url,headers=headers,json=datos_actualizacion)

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

def test_login_fallido(base_url,headers):
    url = f"{base_url}/login"

    response = requests.post(url,headers=headers,json={"email": "sofia.fernandez88@gmail.com"})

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

def test_encadenamiento_crear_y_obtener():
    url = "https://api.restful-api.dev/objects"

    producto = {
        "name":"Sauce Labs Backpack",
        "data":{"price":29.99,"category":"Mochilas"}
    }

    respuesta_creacion = requests.post(url,json=producto)
    assert respuesta_creacion.status_code == 200

    producto_creado = respuesta_creacion.json()
    assert "id" in producto_creado
    producto_id = producto_creado["id"]

    try:
        respuesta_obtencion = requests.get(f"{url}/{producto_id}")
        assert respuesta_obtencion.status_code == 200

        producto_obtenido = respuesta_obtencion.json()
        check.equal(producto_obtenido["id"],producto_id)
        check.equal(producto_obtenido["name"],producto["name"])
        check.equal(producto_obtenido["data"]["price"],producto["data"]["price"])
    finally:
        requests.delete(f"{url}/{producto_id}")

def test_eliminar_usuario(base_url,headers):
    url = f"{base_url}/users/2"
    
    response = requests.delete(url,headers=headers)
    
    # NIVEL 1: STATUS CODE
    assert response.status_code == 204
    
    # NIVEL 2: HEADERS
    assert "Content-Type" not in response.headers
    
    # NIVEL 3 Y 4: ESTRUCTURA Y CONTENIDO
    assert len(response.content) == 0
    
    # NIVEL 5: TIEMPO DE RESPUESTA
    assert response.elapsed.total_seconds() < 2

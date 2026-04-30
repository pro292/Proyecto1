from flask import request, jsonify
from models.Conjunto import Conjunto


def operar_union():
    """realiza la operacion de union"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        union = conjunto1.union(conjunto2)
        return jsonify({
            "resultado": union._elementos,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400


def operar_interseccion():
    """realiza la operacion de interseccion"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        interseccion = conjunto1.interseccion(conjunto2)
        return jsonify({
            "resultado": interseccion._elementos,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400


def operar_diferencia():
    """realiza la operacion de diferencia"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        diferencia = conjunto1.diferencia(conjunto2)
        return jsonify({
            "resultado": diferencia._elementos,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400


def operar_diferencia_simetrica():
    """realiza la operacion de diferencia simetrica"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        diferencia_simetrica = conjunto1.diferencia_simetrica(conjunto2)
        return jsonify({
            "resultado": diferencia_simetrica._elementos,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400


def operar_subconjunto():
    """revisa si conj1 es subconjunto de conj2"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        subconjunto = conjunto1.subconjunto(conjunto2)
        return jsonify({
            "resultado": subconjunto,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400


def operar_superconjunto():
    """revisa si conj1 es superconjunto de conj2"""
    data = request.get_json()
    try:
        conjunto1 = Conjunto.from_lista(data.get("conjunto1", []))
        conjunto2 = Conjunto.from_lista(data.get("conjunto2", []))
        superconjunto = conjunto1.superconjunto(conjunto2)
        return jsonify({
            "resultado": superconjunto,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 400

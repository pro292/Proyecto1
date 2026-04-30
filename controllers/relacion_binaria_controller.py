from models.Relacion import Relacion_Binaria
from models.Conjunto import Conjunto
from flask import request, jsonify


def propiedad_reflexiva():
    """revisa si una relacion cumple con la propiedad reflexiva"""
    """formato del json que se recibe
    {
        "conjunto": [],
        "relacion": [(), (), ()]
    }"""
    data = request.get_json()
    try:
        conjunto = Conjunto.from_lista(data.get("conjunto", []))
        relacion = (Relacion_Binaria.from_conjunto
                    (Relacion_Binaria.list_to_tuple
                     (Conjunto.from_lista(data.get("relacion", [])))))
        resultado = relacion.reflexiva(conjunto)
        return jsonify({
            "resultado": resultado,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "mensaje": str(e),
        }), 400


def propiedad_simetrica():
    """revisa si una relacion cumple con la propiedad simetrica
    formato del json que se recibe:
    {
        "relacion": [(), (), ()]
    }"""
    data = request.get_json()
    try:
        relacion = (Relacion_Binaria.from_conjunto
                    (Relacion_Binaria.list_to_tuple
                     (Conjunto.from_lista(data.get("relacion", [])))))
        resultado = relacion.simetrica()
        return jsonify({
            "resultado": resultado,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "mensaje": str(e),
        }), 400


def propiedad_transitiva():
    """revisa si una relacion cumple con la propiedad transitiva
    formato del json que se recibe:
    {
        "relacion": [(), (), ()]
    }"""
    data = request.get_json()
    try:
        relacion = (Relacion_Binaria.from_conjunto
                    (Relacion_Binaria.list_to_tuple
                     (Conjunto.from_lista(data.get("relacion", [])))))
        resultado = relacion.transitiva()
        return jsonify({
            "resultado": resultado,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "mensaje": str(e),
        }), 400


def propiedad_antisimetrica():
    """revisa si una relacion cumple con la propiedad antisimetrica
    formato del json que se recibe:
    {
        "relacion": [(), (), ()]
    }"""
    data = request.get_json()
    try:
        relacion = (Relacion_Binaria.from_conjunto
                    (Relacion_Binaria.list_to_tuple
                     (Conjunto.from_lista(data.get("relacion", [])))))
        resultado = relacion.antisimetrica()
        return jsonify({
            "resultado": resultado,
            "mensaje": "operacion realizada con exito"
        }), 200
    except ValueError as e:
        return jsonify({
            "mensaje": str(e),
        }), 400

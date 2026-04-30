from flask import Flask
from flask_cors import CORS
from controllers.conjunto_controller import (
    operar_union, operar_interseccion, operar_diferencia,
    operar_diferencia_simetrica, operar_subconjunto, operar_superconjunto
    )
from controllers.relacion_binaria_controller import (
    propiedad_reflexiva, propiedad_simetrica,
    propiedad_transitiva, propiedad_antisimetrica
)

app = Flask(__name__)
CORS(app)

# Registrar rutas
app.add_url_rule(  # ruta de operar_union
    "/conjunto/union",
    view_func=operar_union,
    methods=['POST']
)
app.add_url_rule(  # ruta de operar_interseccion
    "/conjunto/interseccion",
    view_func=operar_interseccion,
    methods=['POST']
)
app.add_url_rule(  # ruta de operar_diferencia
    "/conjunto/diferencia",
    view_func=operar_diferencia,
    methods=['POST']
)
app.add_url_rule(  # ruta de diferencia_simetrica
    "/conjunto/diferenciasimetrica",
    view_func=operar_diferencia_simetrica,
    methods=['POST']
)
app.add_url_rule(  # ruta de operar_subconjunto
    "/conjunto/subconjunto",
    view_func=operar_subconjunto,
    methods=['POST']
)
app.add_url_rule(  # ruta de operar_superconjunto
    "/conjunto/superconjunto",
    view_func=operar_superconjunto,
    methods=['POST']
)
app.add_url_rule(  # ruta de propiedad_reflexiva
    "/relacion/reflexiva",
    view_func=propiedad_reflexiva,
    methods=['POST']
)
app.add_url_rule(  # ruta de propiedad_simetrica
    "/relacion/simetrica",
    view_func=propiedad_simetrica,
    methods=['POST']
)
app.add_url_rule(  # ruta de propiedad_transitiva
    "/relacion/transitiva",
    view_func=propiedad_transitiva,
    methods=['POST']
)
app.add_url_rule(  # ruta de propiedad_antisimetrica
    "/relacion/antisimetrica",
    view_func=propiedad_antisimetrica,
    methods=['POST']
)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000, debug=True)

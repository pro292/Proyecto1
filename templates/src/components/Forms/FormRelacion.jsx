import { useState } from "react";
import SelectorRelacion from "../Selectors/SelectorRelacion"
import relacionAPI from "../../services/RelacionAPI";

function FormRelacion() {
    const [conjunto, setConjunto] = useState("");
    const [relacion, setRelacion] = useState("");
    const [operacion, setOperacion] = useState("reflexiva")
    const [resultado, setResultado] = useState(null)
     
    const parseConjunto = (text) => {
        return text
        .replace(/[{}]/g, "")
        .split(",")
        .map(item => Number(item.trim()))
        .filter(item => !isNaN(item));
    };

    const parseRelacion = (text) => {
        return text
        .replace(/[{}]/g, "")             // quita {}
        .split("),")                      // separa pares
        .map(par => par.replace(/[()]/g, "")) // quita ()
        .map(par => par.split(",").map(n => Number(n.trim())));
    }

    const handleOperar = async () => {
        if (operacion == "reflexiva") {
            try {
                const conj = parseConjunto(conjunto);
                const rel = parseRelacion(relacion);
                const data = await relacionAPI.operar_refl(operacion, conj, rel);
                setResultado(data.resultado);
            } catch(error) {
                alert("Error: " + (error.error || "Hubo un problema con la operacion"));
            }
        } else {
            try {
                const rel =parseRelacion(relacion);
                const data =  await relacionAPI.operar_gen(operacion, rel);
                setResultado(data.resultado);
            } catch(error) {
                alert("Error: " + (error.error || "Hubo un problema con la operacion"));
            }
        }
    }

  return (
    <div>
        <h1>Propiedades de Relaciones</h1>
        <div className="form-group">
            <SelectorRelacion onChange={setOperacion}></SelectorRelacion>
        </div>
        <div className="form-group">
            <label htmlFor="Conjunto">Conjunto</label>
            <input type="text" placeholder="{1, 2, 3}"
            value={conjunto} onChange={(e) => setConjunto(e.target.value)}/>
        </div>
        <div className="form-group">
            <label htmlFor="Relacion">Relacion</label>
            <input type="text" placeholder="{(1,2), (2,1)}"
            value={relacion} onChange={(e) => setRelacion(e.target.value)}/>
        </div>
        <button onClick={handleOperar}>Operar</button>
        {resultado !== null && (
            <div className="result-box">
            <h3>Resultado:</h3>
            <p>{JSON.stringify(resultado)}</p>
            </div>
        )}
    </div>
  )
}

export default FormRelacion
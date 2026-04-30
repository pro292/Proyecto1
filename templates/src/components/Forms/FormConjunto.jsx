import { useState } from "react"
import conjuntoApi from "../../services/ConjuntoApi"
import "./FormConjunto.css"
import SelectorConjunto from "../Selectors/SelectorConjunto"

function FormConjunto() {
  // estados de los inputs y el resultado  
  const [conjuntoA, setConjuntoA] = useState("");
  const [conjuntoB, setConjuntoB] = useState("");
  const [operacion, setOperacion] = useState("union");
  const [resultado, setResultado] = useState(null);

  // funcion para limpiar y convertir el string "{1,2,3}" a un array [1,2,3]
  const parseConjunto = (text) => {
    return text
      .replace(/[{}]/g, "") // quita las llaves
      .split(",")           // divide por comas
      .map(item => item.trim()) // quita espacios
      .filter(item => item !== ""); // filtra vacios
  };

  const handleOperar = async () => {
    try {
      const listaA = parseConjunto(conjuntoA);
      const listaB = parseConjunto(conjuntoB);
      const data = await conjuntoApi.operar(operacion, listaA, listaB);
      setResultado(data.resultado);
    } catch (error) {
      alert("Error: " + (error.error || "Hubo un problema con la operacion"));
    }
  };

  return (
    <div>
        <h1>Operaciones con Conjuntos</h1>
        <div className="form-group">
            <SelectorConjunto onChange={setOperacion}></SelectorConjunto>
        </div>
        <div className="form-group">
            <label htmlFor="ConjuntoA">Conjunto A</label>
            <input type="text" placeholder="Ejemplo: {1, 2, 3}" 
            value={conjuntoA} onChange={(e) => setConjuntoA(e.target.value)}></input>
        </div>
        <div className="form-group">
            <label htmlFor="ConjuntoB">Conjunto B</label>
            <input type="text" placeholder="Ejemplo: {4, 5, 6}"
            value={conjuntoB} onChange={(e) => setConjuntoB(e.target.value)}></input>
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

export default FormConjunto

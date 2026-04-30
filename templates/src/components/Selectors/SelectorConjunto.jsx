import "./SelectorConjunto.css"

function SelectorConjunto({onChange}) {
  return (
    <select onChange={(e) => onChange(e.target.value)}>
      <option value="union">Union</option>
      <option value="interseccion">Interseccion</option>
      <option value="diferencia">Diferencia</option>
      <option value="diferenciasimetrica">Diferencia Simetrica</option>
      <option value="subconjunto">Subconjunto</option>
      <option value="superconjunto">Superconjunto</option>
    </select>
  )
}

export default SelectorConjunto

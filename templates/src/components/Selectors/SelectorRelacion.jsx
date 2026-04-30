function SelectorRelacion({onChange}) {
  return (
    <select onChange={(e) => onChange(e.target.value)}>
        <option value="reflexiva">Reflexiva</option>
        <option value="simetrica">Simetrica</option>
        <option value="transitiva">Transitiva</option>
        <option value="antisimetrica">Antisimetrica</option>
    </select>
  )
}

export default SelectorRelacion
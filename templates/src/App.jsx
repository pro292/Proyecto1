import { Route, Routes } from 'react-router-dom'
import ConjuntoPage from './pages/ConjuntoPage'
import RelacionPage from './pages/RelacionPage'

function App() {
  return (
    <Routes>
        <Route path='/conjunto' element={<ConjuntoPage></ConjuntoPage>}></Route>
        <Route path='/relacion' element={<RelacionPage></RelacionPage>}></Route>
    </Routes>
  )
}

export default App

import axios from 'axios';

// ruta del backend
const URL = 'http://localhost:8000/conjunto';

const conjuntoApi = {
  // Metodo para operar
  // operacion puede ser: union, interseccion, diferencia, etc
  operar: async (operacion, conjunto1, conjunto2) => {
    try {
      const response = await axios.post(`${URL}/${operacion}`, {
          conjunto1: conjunto1,
          conjunto2: conjunto2
      });
      return response.data; // Retorna
    } catch (error) {
      throw error.response ? error.response.data : new Error("Error de conexión");
    }
  }
};

export default conjuntoApi;
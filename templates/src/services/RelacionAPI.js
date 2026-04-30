import axios from "axios"

const URL = 'http://localhost:8000/relacion';

const relacionAPI = {
    
    operar_refl: async (operacion, conj, rel) => {
        try {
            const response = await axios.post(`${URL}/${operacion}`, {
                conjunto: conj,
                relacion: rel
            });
            return response.data;
        } catch(error) {
            throw error.response ? error.response.data : new Error("Error de conexión");
        }
    },

    operar_gen: async (operacion, rel) => {
        try {
            const response = await axios.post(`${URL}/${operacion}`, {
                relacion: rel
            });
            return response.data;
        } catch(error) {
            throw error.response ? error.response.data : new Error("Error de conexión");
        }
    }

}

export default relacionAPI;
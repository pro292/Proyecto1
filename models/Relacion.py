from models.Conjunto import Conjunto
import copy


class Relacion_Binaria:

    """contructor
    crea una relacion vacia que es un conjunto que almacena pares ordenados
    dimension: de tipo entero, almacena la cantidad de pares ordenados
    pares_ordenados: de tipo conjunto, almacena los pares ordenados
                     los cuales seran de tipo tupla"""
    def __init__(self):
        self._pares_ordenados = Conjunto()

    """crea un objeto de tipo relacion a partir de un conjunto
    el conjunto debe seguir el sgt formato
    {(1, 3), (1, 4), (2, 3)}"""
    @classmethod
    def from_conjunto(cls, conj1):
        if cls.pares_ordenados(conj1):
            relacion = cls()
            relacion._pares_ordenados = copy.deepcopy(conj1)
            return relacion
        else:
            raise ValueError("el conjunto no se ajusta al formato correcto")

    """revisa si un conjunto esta formado por pares ordenados
    devolvera true si es asi, false sino
    conj1: de tipo conjunto, sobre el que se realiza la operacion"""
    @staticmethod
    def pares_ordenados(conj1):
        for i in conj1._elementos:
            if not (type(i) is tuple and len(i) == 2):
                return False
        return True

    """convierte un conjunto que contiene tuplas en formato de iista
    a foramato tupla, devuelve una nueva lista con el nuevo formato
    [[1,2], [2,3]] -> [(1,2), (2,3)]"""
    @staticmethod
    def list_to_tuple(conjunto):
        nuevo = Conjunto()
        for (x, y) in conjunto._elementos:
            nuevo.add_end((x, y))
        return nuevo

    # propiedades de una relacion
    """revisa si una relacion R cumple con la propiedad reflexiva
    sobre un conjunto A
    devuelve true si cumple con la propiedad caso contrario false
    A: es de tipo conjunto
    A = {1,2,3}
    R = {(1,1), (2,2), (3,3)}  -> true
    S = {(1,1), (2,2)} -> false"""
    def reflexiva(self, A):
        for i in A._elementos:
            if not self._pares_ordenados.existe((i, i)):
                return False
        return True

    """revisa si una relacion R cumple con la propiedad simetrica
    es una propiedad que no necesita definirse sobre un conjunto
    devuelve true si cumple con la propiedad caso contrario false
    R = {(1,2), (2,1), (3,3)} -> true
    S = {(1,2), (2,2)} -> false"""
    def simetrica(self):
        for i in self._pares_ordenados._elementos:
            x, y = i
            if not self._pares_ordenados.existe((y, x)):
                return False
        return True

    """revisa si una relacion R cumple con la propiedad transitiva
    es una propiedad que no necesita definirse sobre un conjunto
    devuelve true si cumple con la propiedad caso contrario false
    R = {(1,2), (2,3), (1,3)} -> true
    S = {(1,2), (2,3)} -> false"""
    def transitiva(self):
        for (x, y) in self._pares_ordenados._elementos:
            for (t, z) in self._pares_ordenados._elementos:
                if t == y:
                    if not self._pares_ordenados.existe((x, z)):
                        return False
        return True

    """revisa si una relacion R cumple con la propiedad antisimetrica
    es una propiedad que no necesita definirse sobre un conjunto
    devuelve true si cumple con la propiedad caso contrario false
    R = {(1,1), (2,2), (3,3), (1,2), (2,3)} -> true
    S = {(1,2), (2,1), (2,3)} -> false"""
    def antisimetrica(self):
        for (x, y) in self._pares_ordenados._elementos:
            if x != y:
                if self._pares_ordenados.existe((y, x)):
                    return False
        return True

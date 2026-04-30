import copy


class Conjunto:

    """constructor
    crea un conjunto vacio
    elementos: de tipo lista, contiene los elementos del conjunto
    dimension: de tipo entero, define la longitud del conjunto"""
    def __init__(self):
        self._elementos = []
        self._dimension = 0

    """crea un conjunto a partir de una lista
    lista: de tipo lista sera el nuevo conjunto"""
    @classmethod
    def from_lista(cls, lista):
        if not cls.repetidos(lista):
            conjunto = cls()
            conjunto._elementos = copy.deepcopy(lista)
            conjunto._dimension = len(lista)
            print("conjunto creado con exito")
            return conjunto
        else:
            raise ValueError("el conjunto no puede tener elementos repetidos")

    """verifica si hay elementos repetidos en la lista
    si hay al menos un elemento repetido devolvera true
    si no hay repetido devolvera false
    lista: la lista sobre la que se hace la revision    """
    @staticmethod
    def repetidos(lista):
        for i in range(len(lista)):
            cont = 0
            for j in range(len(lista)):
                if lista[i] == lista[j] and type(lista[i]) is type(lista[j]):
                    cont += 1
            if cont > 1:
                return True
        return False

    """representacion por consola"""
    def __str__(self):
        if self._dimension == 0:
            return "elementos: []\ndimension: 0"
        cad = "elementos: ["
        for i in range(0, self._dimension - 1):
            cad += str(self._elementos[i]) + ","
        cad += str(self._elementos[-1]) + "]"
        return cad + "\n" + f"dimension: {self._dimension}"

    # operaciones elementales
    """agrega un nuevo elemento al conjunto en la posicion deseada
    x: de cualquier tipo, el elemento a insertar
    i: de tipo int, es la posicion donde se insertara"""
    def add_pos(self, i, x):
        if not self.existe(x):
            self._elementos.insert(i, x)
            self._dimension += 1
        else:
            raise ValueError(f"el elemento {x} ya existe en el conjunto")

    """agrega un nuevo elemento al inicio del conjunto
    x: de cualquier tipo, el elemento a insertar"""
    def add_begin(self, x):
        if not self.existe(x):
            self.add_pos(0, x)
        else:
            raise ValueError(f"el elemento {x} ya existe en el conjunto")

    """agrega un nuevo elemento al final del conjunto
    x: de cualquier tipo, el elemento a insertar"""
    def add_end(self, x):
        if not self.existe(x):
            self.add_pos(self._dimension, x)
        else:
            raise ValueError(f"el elemento {x} ya existe en el conjunto")

    """revisa si el elemento pasado existe dentro del conjunto
    devuelve true en caso de que se encuentre al menos una vez
    si no lo encuentra devolvera false
    x: de cualquier tipo, es el elemento a buscar"""
    def existe(self, x):
        for i in self._elementos:
            if i == x and type(i) is type(x):
                return True
        return False

    """elimina un elemento del conjunto en la posicion deseada
    i: de tipo int, es la posicion del elemento a eliminar"""
    def del_pos(self, i):
        if i < self._dimension:
            self._elementos.pop(i)
            self._dimension -= 1
        else:
            raise IndexError(f"el indice {i} no existe dentro del conjunto")

    """elimina el elemento deseado del conjunto
    x: de cualquier tipo, el elemento a eliminar"""
    def del_elem(self, x):
        pass

    # operaciones de conjuntos
    """realiza la operacion de union entre dos conjuntos
    retorna un nuevo conjunto que es la union entre ambos
    conj2: de tipo conjunto
    A = [1, 2, 3]
    B = [3, 4, 5]
    union(A, B) -> [1, 2, 3, 4, 5]"""
    def union(self, conj2):
        lista_union = (self._elementos +
                       [m for m in conj2._elementos if not self.existe(m)])
        union = Conjunto()
        union._elementos = copy.deepcopy(lista_union)
        union._dimension = len(lista_union)
        return union

    """realiza la operacion de interseccion entre dos conjuntos
    retorna un nuevo conjunto que es la interseccion de ambos
    conj2: de tipo conjunto
    A = [1, 2, 3, 4]
    B = [3, 4, 5, 6]
    interseccion(A, B) -> [3, 4]"""
    def interseccion(self, conj2):
        interseccion = Conjunto()
        for i in self._elementos:
            if i in conj2._elementos:
                interseccion.add_end(i)
        return interseccion

    """realiza la operacion de diferencia entre dos conjuntos
    retorna un neuvo conjunto que es la diferencia de ambos
    A = [1, 2, 3, 4]
    B = [3, 4, 5]
    diferencia(A, B) -> [1, 2]"""
    def diferencia(self, conj2):
        diferencia = Conjunto()
        for i in self._elementos:
            if i not in conj2._elementos:
                diferencia.add_end(i)
        return diferencia

    """realiza la operacion de diferencia simetrica entre dos conjuntos
    retorna un nuevo conjunto que es la diferencia simetrica de ambos
    se usara la propiedad: AΔB=(A-B)U(B-A)
    A = [1, 2, 3]
    B = [3, 4, 5]
    diferencia(A, B) -> [1, 2, 4, 5]"""
    def diferencia_simetrica(self, conj2):
        diferencia_simetrica = ((self.diferencia(conj2)
                                 .union(conj2.diferencia(self))))
        return diferencia_simetrica

    """verifica si self es subconjunto de conj2
    retorna true si es su subconjunto
    caso contrario retornara false
    A = [1, 2]
    B = [1, 2, 3, 4]
    subconjunto(A, B) -> True"""
    def subconjunto(self, conj2):
        for i in self._elementos:
            if i not in conj2._elementos:
                return False
        return True

    """verifica si self es superconjunto de conj2
    retorna true si es su superconjunto
    caso contrario retorna false
    se usara la propiedad: A.superconjunto(B) <--> B.subconjunto(A)
    A = [1, 2, 3, 4]
    B = [2, 3]
    superconjunto(A, B) -> True"""
    def superconjunto(self, conj2):
        superconjunto = conj2.subconjunto(self)
        return superconjunto

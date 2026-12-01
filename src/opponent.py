"""
Computer Science I - Semestre 2026-3
Equipo: 5
Juego: Memory Game (Doubly linked list para gestion de cartas)
Integrantes: Integrantes: Cusba Marin Gabriel Mateo, Herreño Cifuentes Dilan Santiago

Modulo: opponent.py
contiene las estructuras de datos y los algoritmos del oponente
No depende de pygame ni de game.py, asi que se puede probar de forma independiente
"""

import random


class CardNode:
    """nodo de la lista doblemente enlazada; representa una carta  revelada"""

    def __init__(self, value, position):
        self.value = value  # valor de la carta (por ejemplo un id de simbolo)
        self.position = position  # tupla (fila,columna) en el tablero
        self.prev = None  # nodo anterior
        self.next = None  # nodo siguiente


class DoublyLinkedList:
    """Lista doblemente enlazada con la memoria del oponente
    guarda las cartas que se han visto(y que aun no se han emparejado)
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Utilidades

    def __len__(self):
        return self.size

    def _find_node(self, position):
        """Devuelve el nodo con esa posicion, o None O(n)"""
        current = self.head
        while current is not None:
            if current.position == position:
                return current
            current = current.next
        return None

    def contains_position(self, position):
        return self._find_node(position) is not None

    # ----OPERACIONES PRINCIPALES-------

    def insert_card(self, value, position):
        """Inserta una carta al final (tail) si su posicion no esta registrada
        Retorna true si se inserto,
        false si la posicion ya existia
        complejidad: O(n) por la verificacion de duplicados
        """

        if self.contains_position(position):
            return False

        new_node = CardNode(value, position)

        if self.head is None:  # lista vacia
            self.head = new_node
            self.tail = new_node
        else:  # enlazar al final
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return True

    def remove_by_position(self, position):
        """Elimina el nodo de esa posicion y reconecta sus vecinos
        Retorna True si lo elimino,
        False si no existia
        Complejidad: O(n) para buscar, O(1) para desenlazar
        """
        node = self._find_node(position)
        if node is None:
            return False

        if node.prev is not None:
            node.prev.next = node.next
        else:  # era la cabeza
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:  # era la cola
            self.tail = node.prev

        node.prev = None
        node.next = None
        self.size -= 1
        return True

    def remove_oldest(self):
        """Elimina la cabeza (la carta vista hace más tiempo). O(1).

        Retorna la posición eliminada, o None si la lista está vacía.
        """
        if self.head is None:
            return None

        node = self.head
        self.head = node.next
        if self.head is not None:
            self.head.prev = None
        else:                       # la lista quedó vacía
            self.tail = None

        node.next = None
        self.size -= 1
        return node.position

    

    def search_forward(self, value, exclude_pos):
        """Recorre de head a tail (usando.next) buscamos una carta con el mismo value
        y distinta posicion exclude_pos

        Retorna la posicion encontrada o None. complejidad O(n)
        """

        current = self.head
        while current is not None:
            if current.value == value and current.position != exclude_pos:
                return current.position
            current = current.next
        return None

    def search_backward(self, value, exclude_pos):
        """Recorre de tail a head(usando.prev) buscamos una carta con el mismo value
        y distinta posicion exclude_pos.

        Retorna la posicion encontrada o None. complejidad O(n)
        """

        current = self.tail
        while current is not None:
            if current.value == value and current.position != exclude_pos:
                return current.position
            current = current.prev
        return None

    def find_known_pair(self):
        """Busca dos nodos distintos con el mismo value

        Retorna(pos1,pos2) o None si no hay ningun par conocido.
        complejidad: O(n^2) en el peor caso
        """

        current = self.head
        while current is not None:
            runner = current.next
            while runner is not None:
                if runner.value == current.value:
                    return (current.position, runner.position)
                runner = runner.next
            current = current.next
        return None


class MemoryAI:
    """Oponente del memory game

    usa una DoublyLinkedList como memoria de las cartas reveladas y decide que cartas voltear en
    en cada turno
    """

    def __init__(self, seed=None, memory_limit=None, forget_prob=0.0):
        """
        memory_limit: máximo de cartas que recuerda (None = sin límite).
        forget_prob:  probabilidad (0 a 1) de ignorar lo que sabe en una decisión.
        """
        self.memory = DoublyLinkedList()
        self.planned_second = None
        self.memory_limit = memory_limit
        self.forget_prob = forget_prob
        self._rng = random.Random(seed)

    def observe_card(self, value, position):
        """Registra una carta revelada; si la memoria se llena, olvida la más antigua."""
        self.memory.insert_card(value, position)
        if self.memory_limit is not None:
            while self.memory.size > self.memory_limit:
                self.memory.remove_oldest()

    def _forgets(self):
        """True si en esta decisión la IA 'se olvida' de lo que sabe."""
        return self._rng.random() < self.forget_prob

    def notify_match(self, pos1, pos2):
        """Se emparejaron las cartas, se eliminan de la memoria"""
        self.memory.remove_by_position(pos1)
        self.memory.remove_by_position(pos2)
        self.planned_second = None

    # -------DECISION--------

    def _pick_unknown(self, available_positions, exclude=None):
        """Elige al azar una posición disponible que NO esté en la memoria.

        Si no queda ninguna desconocida, elige cualquiera disponible.
        Retorna None si no hay candidatas.
        """
        candidates = [
            p
            for p in available_positions
            if p != exclude and not self.memory.contains_position(p)
        ]
        if not candidates:  # respaldo: todo es conocido
            candidates = [p for p in available_positions if p != exclude]
        if not candidates:
            return None
        return self._rng.choice(candidates)

    def choose_first_card(self, available_positions):
        """Elige la primera carta del turno

        1.Si se conoce un par, retorna pos1 y planea pos2
        2.Si no, explora una carta nueva( fuera de la memoria  )
        """
        self.planned_second = None

        pair = self.memory.find_known_pair()
        if pair is not None and not self._forgets():
            pos1, pos2 = pair
            self.planned_second = pos2
            return pos1

        return self._pick_unknown(available_positions)

    def choose_second_card(self, first_pos, first_value, available_positions):
        """Elige la segunda carta del turno
        1. si habia una pos2 planeada la retorna
        2. si no, busca hacia atras una carta con el mismo valor que la primera
        3. si no hay coincidencia, explora otra carta desconocida
        """

        # 1. jugada planeada (se valida que siga disponible)
        if self.planned_second is not None:
            planned = self.planned_second
            self.planned_second = None
            if planned in available_positions and planned != first_pos:
                return planned

        # 2. coincidencia conocida en la primera carta
        match = self.memory.search_backward(first_value, exclude_pos=first_pos)
        if match is not None and not self._forgets():
            return match

        # 3. exploracion
        return self._pick_unknown(available_positions, exclude=first_pos)

"""
Computer Science I - Semestre 2026-3
Equipo: 5
Juego: Memory Game (Doubly linked list para gestion de cartas)
Integrantes: Cusba Marin Gabriel Mateo, Herreño Cifuentes Dilan Santiago

Modulo: tests.py
pruebas unitarias de DoublyLinkedList y memoryAi
"""

import unittest

from opponent import DoublyLinkedList, MemoryAI


class TestDoublyLinkedList(unittest.TestCase):

    def setUp(self):
        self.d11 = DoublyLinkedList()

    def test_insert_links_both_directions(self):
        self.d11.insert_card("A", (0, 0))
        self.d11.insert_card("B", (0, 1))
        self.assertEqual(self.d11.size, 2)
        self.assertIs(self.d11.head.next, self.d11.tail)
        self.assertIs(self.d11.tail.prev, self.d11.head)

    def test_insert_does_not_duplicate_position(self):
        self.assertTrue(self.d11.insert_card("A", (0, 0)))
        self.assertFalse(self.d11.insert_card("A", (0, 0)))
        self.assertEqual(self.d11.size, 1)

    def test_remove_middle(self):
        for i in range(3):
            self.d11.insert_card(i, (0, i))
        self.assertTrue(self.d11.remove_by_position((0, 1)))
        self.assertEqual(self.d11.size, 2)
        self.assertIs(self.d11.head.next, self.d11.tail)
        self.assertIs(self.d11.tail.prev, self.d11.head)

    def test_remove_head_and_tail(self):
        for i in range(3):
            self.d11.insert_card(i, (0, i))
        self.d11.remove_by_position((0, 0))
        self.assertEqual(self.d11.head.position, (0, 1))
        self.assertIsNone(self.d11.head.prev)
        self.d11.remove_by_position((0, 2))
        self.assertEqual(self.d11.tail.position, (0, 1))
        self.assertIsNone(self.d11.tail.next)

    def test_remove_last_node_empties_list(self):
        self.d11.insert_card("A", (0, 0))
        self.d11.remove_by_position((0, 0))
        self.assertIsNone(self.d11.tail)
        self.assertEqual(self.d11.size, 0)
        self.assertIsNone(self.d11.head)

    def test_remove_missing_returns_false(self):
        self.assertFalse(self.d11.remove_by_position((9, 9)))

    def test_search_forward_vs_backward(self):
        self.d11.insert_card("A", (0, 0))
        self.d11.insert_card("A", (0, 1))
        self.d11.insert_card("A", (1, 0))
        # Excluyendo (1,0):forward halla la mas antigua, backward la mas reciente
        self.assertEqual(self.d11.search_forward("A", (1, 0)), (0, 0))
        self.assertEqual(self.d11.search_backward("A", (1, 0)), (0, 1))

    def test_search_returns_none_when_absent(self):
        self.d11.insert_card("A", (0, 0))
        self.assertIsNone(self.d11.search_forward("A", (0, 0)))
        self.assertIsNone(self.d11.search_backward("B", (0, 1)))

    def test_find_known_pair(self):
        self.d11.insert_card("1", (0, 0))
        self.d11.insert_card("2", (0, 1))
        self.assertIsNone(self.d11.find_known_pair())
        self.d11.insert_card("1", (1, 0))
        self.assertEqual(self.d11.find_known_pair(), ((0, 0), (1, 0)))

    def test_remove_oldest(self):
        for i in range(3):
            self.d11.insert_card(i, (0, i))
        self.assertEqual(self.d11.remove_oldest(), (0, 0))
        self.assertEqual(self.d11.head.position, (0, 1))
        self.assertIsNone(self.d11.head.prev)
        self.assertEqual(self.d11.size, 2)


class Test_memoryAI(unittest.TestCase):

    def test_plays_known_pair(self):
        ai = MemoryAI(seed=1)
        ai.observe_card(5, (0, 0))
        ai.observe_card(5, (1, 1))
        available = [(0, 0), (1, 1), (0, 1), (1, 0)]
        first = ai.choose_first_card(available)
        self.assertEqual(first, (0, 0))
        second = ai.choose_second_card(first, 5, available)
        self.assertEqual(second, (1, 1))

    def test_second_card_uses_memory_match(self):
        ai = MemoryAI(seed=1)
        ai.observe_card(7, (0, 0))
        avilable = [(0, 0), (0, 1), (1, 0)]
            # La primera carta recien volteada (0,1) vale 7 y coincide con la memoria
        ai.observe_card(7, (0, 1))
        self.assertEqual(ai.choose_second_card((0, 1), 7, avilable), (0, 0))

    def test_first_card_explores_unkown(self):
        ai = MemoryAI(seed=1)
        ai.observe_card(1, (0, 0))
        available = [(0, 0), (0, 1)]
        self.assertEqual(ai.choose_first_card(available), (0, 1))

    def test_second_never_equals_first(self):
        ai = MemoryAI(seed=3)
        available = [(0, 0), (0, 1), (1, 0), (1, 1)]
        for i in range(50):
            first = ai.choose_first_card(available)
            second = ai.choose_second_card(first, 0, available)
            self.assertNotEqual(first, second)

    def test_notify_match_clears_memory(self):
        ai = MemoryAI(seed=1)
        ai.observe_card(5, (0, 0))
        ai.observe_card(5, (1, 1))
        ai.notify_match((0, 0), (1, 1))
        self.assertEqual(ai.memory.size, 0)
        self.assertIsNone(ai.memory.find_known_pair())

class TestMemoryLimit(unittest.TestCase):

    def test_memory_limit_forgets_oldest(self):
        ai = MemoryAI(seed=1, memory_limit=2)
        ai.observe_card(1, (0, 0))
        ai.observe_card(2, (0, 1))
        ai.observe_card(3, (1, 0))      # supera el límite: se olvida (0,0)
        self.assertEqual(ai.memory.size, 2)
        self.assertFalse(ai.memory.contains_position((0, 0)))

    def test_always_forgets_ignores_known_pair(self):
        ai = MemoryAI(seed=1, forget_prob=1.0)
        ai.observe_card(5, (0, 0))
        ai.observe_card(5, (1, 1))
        available = [(0, 0), (1, 1), (0, 1), (1, 0)]
        self.assertIn(ai.choose_first_card(available), [(0, 1), (1, 0)])

if __name__ == "__main__":
        unittest.main()

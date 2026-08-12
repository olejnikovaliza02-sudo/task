import unittest


class Node:
    """Узел списка"""

    def __init__(self, value):
        self.value = value
        self.next = None


class List:
    """Односвязный список"""

    def __init__(self):
        self.head = None

    def append(self, value):
        """Добавление элемента в конец списка"""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node

    def remove_odd(self):
        """Удаление всех элементов с нечётными значениями"""
        while self.head is not None and self.head.value % 2 != 0:
            self.head = self.head.next

        current = self.head

        while current is not None and current.next is not None:
            if current.next.value % 2 != 0:
                current.next = current.next.next
            else:
                current = current.next

    def print_list(self):
        """Вывод элементов списка"""
        current = self.head

        while current is not None:
            print(current.value, end=" ")
            current = current.next

        print()


class TestList(unittest.TestCase):
    """Модульные тесты"""

    def test_append_to_empty_list(self):
        """Добавление элемента"""
        linked_list = List()

        linked_list.append(59)

        self.assertIsNotNone(linked_list.head)
        self.assertEqual(linked_list.head.value, 59)
        self.assertIsNone(linked_list.head.next)

    def test_append_multiple_elements(self):
        """Добавление нескольких элементов"""
        linked_list = List()

        linked_list.append(10)
        linked_list.append(27)
        linked_list.append(33)

        self.assertEqual(linked_list.head.value, 10)
        self.assertEqual(linked_list.head.next.value, 27)
        self.assertEqual(linked_list.head.next.next.value, 33)
        self.assertIsNone(linked_list.head.next.next.next)

    def test_remove_odd(self):
        """Удаление нечётных элементов"""
        linked_list = List()

        linked_list.append(3)
        linked_list.append(2)
        linked_list.append(8)
        linked_list.append(4)
        linked_list.append(5)

        linked_list.remove_odd()

        self.assertEqual(linked_list.head.value, 2)
        self.assertEqual(linked_list.head.next.value, 8)
        self.assertEqual(linked_list.head.next.next.value, 4)
        self.assertIsNone(linked_list.head.next.next.next)


    def test_remove_odd_from_all_list(self):
        """Все элементы нечетные"""
        linked_list = List()

        linked_list.append(7)
        linked_list.append(9)
        linked_list.append(5)

        linked_list.remove_odd()

        self.assertIsNone(linked_list.head)

    def test_remove_odd_when_no_odd_elements(self):
        """Нет нечетных элементов"""
        linked_list = List()

        linked_list.append(22)
        linked_list.append(48)
        linked_list.append(66)

        linked_list.remove_odd()

        self.assertEqual(linked_list.head.value, 22)
        self.assertEqual(linked_list.head.next.value, 48)
        self.assertEqual(linked_list.head.next.next.value, 66)
        self.assertIsNone(linked_list.head.next.next.next)


if __name__ == "__main__":
    unittest.main()
import unittest
from typing import Optional

from solution import ListNode, Solution


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    values = []
    seen_nodes: set[int] = set()
    while head is not None:
        node_id = id(head)
        if node_id in seen_nodes:
            raise AssertionError("result contains a cycle")
        seen_nodes.add(node_id)
        values.append(head.val)
        head = head.next
    return values


class TestReverseLinkedList(unittest.TestCase):
    def test_examples_and_edge_cases(self) -> None:
        test_cases = [
            ("example one", [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
            ("example two", [1, 2], [2, 1]),
            ("example three empty list", [], []),
            ("single node at minimum value", [-5000], [-5000]),
            ("duplicate values preserve their positions", [1, 2, 1, 3], [3, 1, 2, 1]),
            ("negative and boundary values", [0, -1, 1, -5000, 5000], [5000, -5000, 1, -1, 0]),
            ("two nodes at opposite value bounds", [5000, -5000], [-5000, 5000]),
        ]

        for name, input_values, expected in test_cases:
            with self.subTest(name=name):
                head = build_list(input_values)
                result = Solution().reverseList(head)
                self.assertEqual(list_values(result), expected)

    def test_maximum_node_count(self) -> None:
        input_values = list(range(-2500, 2500))
        head = build_list(input_values)

        result = Solution().reverseList(head)

        result_values = list_values(result)
        self.assertEqual(len(result_values), 5000)
        self.assertEqual(result_values, list(reversed(input_values)))


if __name__ == "__main__":
    unittest.main()

import unittest
from contextlib import redirect_stdout
from io import StringIO
from bst_progress import BSTProgress


class TestBSTProgress(unittest.TestCase):
    def setUp(self):
        self.bst = BSTProgress()
        for page, name in [(30, "小明"), (80, "小華"), (50, "小美"),
                           (20, "小陳"), (100, "小林"), (50, "小王")]:
            self.bst.insert(page, name)

    def test_insert_and_search(self):
        self.bst.insert(50, "小美")
        self.assertEqual(self.bst.search(50), ["小美", "小王"])
        self.assertIsNone(self.bst.search(99))
        self.bst.search(50).clear()
        self.assertEqual(len(self.bst.search(50)), 2)

    def test_inorder(self):
        with redirect_stdout(StringIO()):
            rows = self.bst.inorder()
        self.assertEqual([p for _, p in rows], [20, 30, 50, 50, 80, 100])

    def test_range(self):
        self.assertEqual(self.bst.range_search(30, 80),
                         [("小明", 30), ("小美", 50), ("小王", 50), ("小華", 80)])
        self.assertEqual(len(self.bst.range_search(50, 50)), 2)
        self.assertEqual(self.bst.range_search(51, 79), [])

    def test_delete_shared_node(self):
        self.assertTrue(self.bst.delete(50, "小美"))
        self.assertEqual(self.bst.search(50), ["小王"])
        self.assertFalse(self.bst.delete(50, "小美"))

    def test_delete_leaf(self):
        self.assertTrue(self.bst.delete(20, "小陳"))
        self.assertIsNone(self.bst.search(20))

    def test_delete_two_children(self):
        self.assertTrue(self.bst.delete(30, "小明"))
        self.assertIsNone(self.bst.search(30))
        self.assertEqual(self.bst.search(50), ["小美", "小王"])
        self.assertEqual([p for _, p in self.bst.range_search(0, None)], [20, 50, 50, 80, 100])

    def test_delete_one_child(self):
        self.bst.delete(20, "小陳")
        self.bst.delete(30, "小明")
        self.assertEqual(self.bst.root.progress, 80)

    def test_update(self):
        self.assertTrue(self.bst.update("小明", 30, 60))
        self.assertIsNone(self.bst.search(30))
        self.assertEqual(self.bst.search(60), ["小明"])
        self.assertTrue(self.bst.update("小明", 60, 60))
        self.assertFalse(self.bst.update("不存在", 60, 90))
        self.bst.insert(90, "小明")
        self.assertFalse(self.bst.update("小明", 60, 90))
        self.assertEqual(self.bst.search(60), ["小明"])

    def test_empty(self):
        bst = BSTProgress()
        self.assertIsNone(bst.search(0))
        self.assertEqual(bst.range_search(0, 10), [])
        self.assertFalse(bst.delete(0, "小明"))
        bst.insert(0, "小明")
        self.assertTrue(bst.delete(0, "小明"))
        self.assertIsNone(bst.root)

    def test_invalid(self):
        for page in [-1, 1.5, True, "30"]:
            with self.assertRaises(ValueError):
                self.bst.insert(page, "小明")
        with self.assertRaises(ValueError):
            self.bst.insert(30, " ")
        with self.assertRaises(ValueError):
            self.bst.range_search(80, 30)
        with self.assertRaises(ValueError):
            self.bst.update("小明", 30, -1)
        self.assertEqual(self.bst.search(30), ["小明"])


if __name__ == "__main__":
    unittest.main()

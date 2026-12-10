"""線上讀書會：以二元搜尋樹管理閱讀進度。"""


class BSTNode:
    def __init__(self, progress, name):
        self.progress = progress
        self.members = [name]
        self.left = None
        self.right = None


class BSTProgress:
    def __init__(self):
        self.root = None

    @staticmethod
    def _validate_progress(progress):
        if type(progress) is not int or progress < 0:
            raise ValueError("閱讀頁數必須是非負整數")

    @staticmethod
    def _validate_name(name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("成員名稱不得為空")

    def insert(self, progress, name):
        """新增成員；相同頁數共用節點，避免同頁重複名稱。"""
        self._validate_progress(progress)
        self._validate_name(name)
        self.root = self._insert(self.root, progress, name)

    def _insert(self, node, progress, name):
        if node is None:
            return BSTNode(progress, name)
        if progress < node.progress:
            node.left = self._insert(node.left, progress, name)
        elif progress > node.progress:
            node.right = self._insert(node.right, progress, name)
        elif name not in node.members:
            node.members.append(name)
        return node

    def search(self, progress):
        """查詢指定頁數；找不到回傳 None，找到則回傳名稱清單的副本。"""
        self._validate_progress(progress)
        current = self.root
        while current is not None:
            if progress == current.progress:
                return current.members.copy()
            if progress < current.progress:
                current = current.left
            else:
                current = current.right
        return None

    def inorder(self):
        """中序走訪：印出所有成員，並回傳 (名稱, 頁數) 清單。"""
        results = self.range_search(0, None)
        for name, progress in results:
            print(f"{name}：{progress} 頁")
        return results

    def range_search(self, min_progress, max_progress):
        """含上下界的區間查詢；None 表示沒有上界。"""
        self._validate_progress(min_progress)
        if max_progress is not None:
            self._validate_progress(max_progress)
            if min_progress > max_progress:
                raise ValueError("起始頁數不可大於結束頁數")
        results = []
        self._range_search(self.root, min_progress, max_progress, results)
        return results

    def _range_search(self, node, low, high, results):
        if node is None:
            return
        if node.progress > low:
            self._range_search(node.left, low, high, results)
        if low <= node.progress and (high is None or node.progress <= high):
            for name in node.members:
                results.append((name, node.progress))
        if high is None or node.progress < high:
            self._range_search(node.right, low, high, results)

    def delete(self, progress, name):
        """移除指定頁數的一位成員；成功回傳 True。"""
        self._validate_progress(progress)
        self._validate_name(name)
        self.root, removed = self._delete(self.root, progress, name)
        return removed

    def _delete(self, node, progress, name):
        if node is None:
            return None, False
        if progress < node.progress:
            node.left, removed = self._delete(node.left, progress, name)
        elif progress > node.progress:
            node.right, removed = self._delete(node.right, progress, name)
        else:
            if name not in node.members:
                return node, False
            node.members.remove(name)
            if not node.members:
                node = self._remove_node(node)
            return node, True
        return node, removed

    def _remove_node(self, node):
        # 沒有子節點或只有一個子節點時，直接接回子樹。
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        # 有兩個子節點時，取右子樹最小的節點（中序後繼）。
        node.right, successor = self._pop_min(node.right)
        node.progress = successor.progress
        node.members = successor.members
        return node

    def _pop_min(self, node):
        if node.left is None:
            return node.right, node
        node.left, minimum = self._pop_min(node.left)
        return node, minimum

    def update(self, name, old_progress, new_progress):
        """更新成員進度：先確認舊資料，再刪除舊紀錄並插入新紀錄。"""
        self._validate_name(name)
        self._validate_progress(old_progress)
        self._validate_progress(new_progress)
        if name not in (self.search(old_progress) or []):
            return False
        if old_progress == new_progress:
            return True
        if name in (self.search(new_progress) or []):
            return False
        self.delete(old_progress, name)
        self.insert(new_progress, name)
        return True


if __name__ == "__main__":
    bst = BSTProgress()
    for progress, name in [(30, "小明"), (80, "小華"), (50, "小美"),
                           (20, "小陳"), (100, "小林"), (50, "小王")]:
        bst.insert(progress, name)
    print("===== 所有成員閱讀進度 =====")
    bst.inorder()
    print("\n===== 查詢 50 頁的成員 =====")
    print(bst.search(50) or "找不到符合的成員")
    print("\n===== 查詢 30～80 頁 =====")
    for name, progress in bst.range_search(30, 80):
        print(f"{name}：{progress} 頁")
    print("\n===== 小明從 30 頁更新至 60 頁 =====")
    bst.update("小明", 30, 60)
    bst.inorder()

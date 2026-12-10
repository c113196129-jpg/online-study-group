
# Online Study Group

線上讀書會進度追蹤系統

## 專案介紹
本系統用於追蹤讀書會成員的學習進度，方便成員查詢及管理閱讀紀錄。

## 使用資料結構
- Linked List：進度紀錄
- Hash Table：成員查詢
- Binary Search Tree (BST)：依進度查詢

## BST 負責功能
- 新增成員讀書進度
- 查詢指定閱讀進度
- 依閱讀進度由低到高排序
- 查詢指定進度區間
- 支援多位成員具有相同進度

## 開發語言
Python

## BST 執行方式

需要 Python 3，不需安裝額外套件。

```bash
python bst_progress.py
python -m unittest -v test_bst_progress
```

## BST 整合介面

| 方法 | 功能 | 回傳 |
| --- | --- | --- |
| `insert(progress, name)` | 新增閱讀進度 | None |
| `search(progress)` | 查詢指定頁數 | 成員清單或 None |
| `inorder()` | 依頁數排序並印出 | (名稱, 頁數) 清單 |
| `range_search(min_progress, max_progress)` | 含上下界的區間查詢 | (名稱, 頁數) 清單 |
| `delete(progress, name)` | 移除指定成員的進度 | bool |
| `update(name, old_progress, new_progress)` | 更新既有進度 | bool |

頁數為非負整數，名稱不得為空。同頁多人共用節點，同頁同名不重複新增。
目前以名稱及頁數識別紀錄；正式整合前需與 Hash Table、Linked List 負責人確認唯一成員 ID、目前進度及歷史紀錄的同步規則。
BST 為一般未平衡二元搜尋樹，操作在平衡情況通常為 O(log n)，最差可退化至 O(n)；輸出多位成員與清單內搜尋另需計入成本。

## 開發狀態

- BST 核心功能、刪除、更新及 10 項單元測試已建立。
- Linked List 與 Hash Table 尚待組員提供及整合。

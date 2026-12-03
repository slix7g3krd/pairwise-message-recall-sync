# pairwise-message-recall-sync

## 领域

应用开发

## 主题

消息撤回与多端同步

## 说明

撤回按广播同步、队列按事件序、状态按服务端确认。

## 目录

- `mobile/__init__.py`
- `mobile/recall.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_recall.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

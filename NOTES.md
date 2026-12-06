# 任务笔记

## 目标
新增 `hello_ai_factory.py`，提供 `greet()` 函数返回字符串 `'hello ai factory'`；新增 `test_hello_ai_factory.py`，用 pytest 断言 `greet()` 返回值。

## 变更
- `hello_ai_factory.py`：实现 `greet()`，返回 `'hello ai factory'`。
- `test_hello_ai_factory.py`：pytest 测试，断言 `greet() == 'hello ai factory'`。

## 验证
执行 `python -m pytest test_hello_ai_factory.py -v`：

```
test_hello_ai_factory.py::test_greet_returns_hello_ai_factory PASSED [100%]
1 passed in 0.01s
```

## 验收条件核对
1. ✅ `hello_ai_factory.py` 存在且 `greet()` 返回 `'hello ai factory'`。
2. ✅ `test_hello_ai_factory.py` 中的 pytest 测试通过。

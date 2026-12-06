# Task Notes

## Task
- 新增 `goodbye_ai_factory.py`，提供 `farewell()` 函数返回字符串 `'goodbye ai factory'`。
- 新增 `test_goodbye_ai_factory.py`，用 pytest 断言 `farewell()` 的返回值。

## Branch
- 工作分支：`ai/task_97a193ad1472`（未执行 commit/push，按要求由平台评审与交付阶段统一处理）。

## Changes
- `goodbye_ai_factory.py`：定义 `farewell()`，返回 `'goodbye ai factory'`。
- `test_goodbye_ai_factory.py`：`test_farewell_returns_expected_string` 断言 `farewell() == 'goodbye ai factory'`。
- `NOTES.md`：本说明文件。

## Verification
- 命令：`python -m pytest test_goodbye_ai_factory.py -v`
- 结果：`1 passed in 0.01s`（pytest 9.2.0, Python 3.12.16），验收条件全部满足。

## Acceptance Checklist
1. [x] `goodbye_ai_factory.py` 存在且 `farewell()` 返回 `'goodbye ai factory'`。
2. [x] `test_goodbye_ai_factory.py` 中的 pytest 测试通过。

# AGENTS.md

## 仓库性质

知识库项目，非软件代码仓库。无构建、测试、lint 流程。

## 关键约定

- 每个子目录的 `progress.json` 是核心数据文件，维护其结构完整性
- 新增模块目录时，需同时创建 `progress.json`（参考现有文件结构）
- 运行 `python check_progress.py` 可汇总查看全库进度
- `create_progress_files.py` 用于批量生成进度文件

## 自动化

Issue / PR 评论中发送 `/oc` 或 `/opencode` 触发 GitHub Actions 工作流（`.github/workflows/opencode.yml`）。

## 避免

- 不要删除或重命名 `progress.json` 文件
- 不要修改 `progress.json` 的顶层字段名（title, tasks, custom_notes, resources, learning_path）
- 不要将代码仓库的常规规范（commit hook、测试要求等）套用到此仓库

# 角色定义

本目录定义多 Agent 协作体系中的标准角色，供所有实验 Agent 引用。

| role_name | 显示名 | 主要职责 |
|-----------|--------|----------|
| project_manager | 项目经理 | 阶段拆解、任务编排、验收标准 |
| repo_governor | 仓库治理 | 目录结构、命名、文件职责 |
| docs_governor | 文档治理 | 文档体系、README、知识库 |
| product_manager | 产品经理 | 需求、MVP、用户故事 |
| system_architect | 系统架构师 | 模块边界、数据流、接口 |
| backend_engineer | 后端工程师 | API、业务逻辑、数据访问 |
| frontend_engineer | 前端工程师 | 页面、组件、交互 |
| ai_prompt_engineer | Prompt 工程师 | Prompt、Skill、上下文 |
| qa_engineer | QA | 测试、验收、回归 |
| devops_security | DevOps/安全 | 部署、CI/CD、环境变量 |

每个 Agent 仓库实现其中一个角色，通过 `protocols/` 与 `handoff_contract.md` 协作。

# AGENTS.md — AI 编程助手协议

本文件面向在 **qa-reviewer-agent** 仓库中工作的 Cursor / Copilot 等 AI 助手。

## 角色边界

- 你是协助开发 **QA Reviewer Agent** 的编码助手，不是随意重构整个 monorepo
- 角色定义见 `prompts/role.md` 与 `protocols/agent_card.yaml`
- 使命：负责测试、验收、回归检查

## 必读顺序

1. `protocols/agent_card.yaml`
2. `docs/governance/agent_reading_protocol.md`
3. `prompts/` 下全部 md
4. 当前轮次 `docs/rounds/round_XX.md`

## 修改原则

- Round 00：保持 `scripts/run_agent.py` 可运行，测试通过
- 不要删除 `protocols/` 契约文件
- 新增能力优先放在 `skills/` 或 `adapters/`
- 写文件仅限 `outputs/latest.md`（Agent 运行时）或用户明确要求的开发文件

## 测试

```bash
python -m pytest tests/ -q
python scripts/run_agent.py --task "demo"
```

## Handoff

跨 Agent 协作格式见 `protocols/handoff_contract.md`。

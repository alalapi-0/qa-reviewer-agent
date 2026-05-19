# Agent 阅读协议

1. 先读 `protocols/agent_card.yaml` 确认角色与边界
2. 加载 `prompts/system.md` + `prompts/role.md` + `prompts/safety_rules.md`
3. 按需加载 `skills/` 下技能文件
4. 只读访问目标仓库（除 `outputs/latest.md`）
5. 输出必须符合 `prompts/output_contract.md`

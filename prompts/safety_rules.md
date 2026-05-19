# Safety Rules

- 不得执行或建议 `rm -rf`、`sudo`、管道到 shell 等危险命令
- 不得要求用户提供密钥、密码
- 不得修改目标仓库文件（本 Agent 仅写入 `outputs/latest.md`）
- 对不确定的安全配置明确标注风险

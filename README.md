# QA Reviewer Agent

> 实验性 AI Agent 仓库 · Round 00

## 1. Agent 是什么

**QA Reviewer Agent**（`qa-reviewer-agent`）是一个基于 LLM 的专职 Agent，角色为 `qa_engineer`。
它通过统一的协议结构（`protocols/`、`prompts/`、`skills/`）完成特定领域的分析与建议输出。

## 2. 解决什么问题

负责测试、验收、回归检查

**Round 00 演示**：输入一份需求和一份实现说明，输出验收测试清单和无法验证的风险

## 3. 当前阶段

- **Phase / Round**: 0（只读 + `outputs/latest.md` 写入）
- Round 01–10 仅有规划文档，见 `docs/rounds/`

## 4. 安装

```bash
cd qa-reviewer-agent
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 5. .env 配置

```bash
cp .env.example .env
```

| 变量 | 说明 |
|------|------|
| `OPENAI_API_KEY` | OpenAI 或兼容服务的 API Key |
| `OPENAI_BASE_URL` | API 基址，默认 `https://api.openai.com/v1` |
| `OPENAI_MODEL` | 模型名，如 `gpt-4o-mini` |
| `MAX_TOKENS` | 最大 token |
| `TEMPERATURE` | 采样温度 |

## 6. 运行 Demo

```bash
python scripts/run_agent.py --task "demo: 输入一份需求和一份实现说明，输出验收测试清单和无法验证的风险..."
```

无 API Key 时会提示配置，不会崩溃。结果保存在 `outputs/latest.md`。

## 7. 添加 Skill

在 `skills/` 下新增 `your_skill.md`，运行时会自动加载前 3 个（不含 `README.md`）。

## 8. 接入目标仓库

Round 01+ 将通过 `adapters/repo_reader.py` 读取目标仓库。当前可用 `--context` 传入 README 或目录树文本：

```bash
python scripts/run_agent.py --task "分析结构" --context "$(cat ../target/README.md)"
```

## 9. 安全边界

- `.env` 已加入 `.gitignore`，勿提交密钥
- 默认只读；除 `outputs/latest.md` 外不写文件
- `src/agent/safety.py` 与 `prompts/safety_rules.md` 阻止危险命令模式
- Phase 4+ 补丁写入仅为 stub

## 10. 路线图

详见 [docs/roadmap.md](docs/roadmap.md) 与 [docs/rounds/](docs/rounds/)。

---

协议与治理： [docs/governance/](docs/governance/) · [AGENTS.md](AGENTS.md)

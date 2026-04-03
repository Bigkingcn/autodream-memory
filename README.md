# AutoDream Memory — OpenClaw 自动记忆整理

> **OpenClaw 代理的 24 小时记忆整理子代理**
> 
> *24/7 automatic memory consolidation for OpenClaw agents*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![SkillHub](https://img.shields.io/badge/SkillHub-autodream--memory-blue)](https://clawhub.ai/skills/autodream)
[![GitHub stars](https://img.shields.io/github/stars/Bigkingcn/autodream-memory?style=social)](https://github.com/Bigkingcn/autodream-memory)

---

## 📖 目录

- [什么是 AutoDream Memory](#-什么是-autodream-memory)
- [快速开始](#-快速开始)
- [配置说明](#-配置说明)
- [使用示例](#-使用示例)
- [整理报告示例](#-整理报告示例)
- [与 autodream-core 的区别](#-与-autodream-core-的区别)
- [常见问题](#-常见问题)
- [更新日志](#-更新日志)

---

## 🧠 什么是 AutoDream Memory

**AutoDream Memory** 是专为 OpenClaw 设计的自动记忆整理子代理，基于 `autodream-core` 引擎构建。

### 核心功能

- ⏰ **自动触发** — 24 小时 + 5 个会话后自动运行
- 🧹 **四阶段整理** — Orientation → Gather → Consolidation → Prune
- 📊 **详细报告** — 每次整理生成可视化报告
- 🔒 **安全保护** — 只读模式、锁文件、备份支持
- 📦 **开箱即用** — 零配置，安装即可用

### 适用场景

| 场景 | 推荐使用 |
|------|----------|
| 个人 OpenClaw 工作区 | ✅ 完美匹配 |
| 团队共享工作区 | ⚠️ 需配合 memory-mesh-core |
| 高频使用（每天 10+ 会话） | ✅ 强烈推荐 |
| 低频使用（每周 <5 会话） | ⚠️ 可手动触发 |

---

## 🚀 快速开始

### 前置要求

- OpenClaw v2026.4.0+
- 已有 MEMORY.md 文件
- Python 3.8+

### 安装

```bash
# 方式 1: 使用 skillhub (推荐)
skillhub install autodream

# 方式 2: 使用 clawhub
clawhub install autodream-memory

# 方式 3: 手动安装
git clone https://github.com/Bigkingcn/autodream-memory.git
cp -r autodream-memory/skills/autodream ~/.openclaw/workspace-research/skills/
```

### 验证安装

```bash
# 检查技能文件
ls -la ~/.openclaw/workspace-research/skills/autodream/
```

### 首次运行

```bash
# 手动触发一次（推荐先测试）
python3 ~/.openclaw/workspace-research/skills/autodream/scripts/autodream_cycle.py --workspace ~/.openclaw/workspace-research --force

# 查看整理报告
cat ~/.openclaw/workspace-research/memory/dream-report-*.md
```

### 设置自动运行

```bash
# 配置 24 小时定时任务
bash ~/.openclaw/workspace-research/skills/autodream/scripts/setup_24h.sh
```

---

## ⚙️ 配置说明

### 配置文件位置

`~/.openclaw/workspace-research/skills/autodream/config/config.json`

### 完整配置示例

```json
{
  "interval_hours": 24,
  "min_sessions": 5,
  "max_memory_lines": 200,
  "backup_enabled": true,
  "backup_retention_days": 90,
  "stale_days": 30,
  "merge_threshold": 0.85,
  "dry_run": false,
  "verbose": true,
  "report_format": "markdown"
}
```

### 配置参数说明

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `interval_hours` | number | `24` | 自动触发间隔（小时） |
| `min_sessions` | number | `5` | 最少新增会话数触发 |
| `max_memory_lines` | number | `200` | MEMORY.md 最大行数 |
| `backup_enabled` | boolean | `true` | 启用备份 |
| `backup_retention_days` | number | `90` | 备份保留天数 |
| `stale_days` | number | `30` | 过期条目阈值（天） |
| `merge_threshold` | number | `0.85` | 相似度合并阈值（0-1） |
| `dry_run` | boolean | `false` | 预览模式（不修改文件） |
| `verbose` | boolean | `true` | 详细日志输出 |
| `report_format` | string | `"markdown"` | 报告格式（markdown/json） |

---

## 📚 使用示例

### 示例 1: 手动强制运行

```bash
python3 skills/autodream/scripts/autodream_cycle.py \
  --workspace ~/.openclaw/workspace-research \
  --force
```

### 示例 2: 预览模式（不执行修改）

```bash
python3 skills/autodream/scripts/autodream_cycle.py \
  --workspace ~/.openclaw/workspace-research \
  --dry-run
```

### 示例 3: 查看详细日志

```bash
python3 skills/autodream/scripts/autodream_cycle.py \
  --workspace ~/.openclaw/workspace-research \
  --force \
  --verbose
```

### 示例 4: 自定义配置运行

```bash
# 临时修改配置
cat > skills/autodream/config/config.json << 'EOF'
{
  "interval_hours": 12,
  "min_sessions": 3,
  "max_memory_lines": 150
}
EOF

# 运行
python3 skills/autodream/scripts/autodream_cycle.py --workspace ~/.openclaw/workspace-research --force
```

### 示例 5: 查看整理历史

```bash
# 列出所有整理报告
ls -la ~/.openclaw/workspace-research/memory/dream-report-*.md

# 查看最新报告
tail -100 ~/.openclaw/workspace-research/memory/dream-report-$(date +%Y%m%d).md
```

---

## 📊 整理报告示例

运行后生成的报告示例：

```markdown
# AutoDream 整理报告 — 2026-04-03 18:00

## 📈 整理概览

| 指标 | 数值 |
|------|------|
| 整理前条目数 | 42 |
| 整理后条目数 | 35 |
| 删除过期条目 | 5 |
| 合并重复条目 | 3 |
| 转换相对日期 | 8 |
| 整理前总行数 | 245 |
| 整理后总行数 | 178 |

## 📝 主要变更

### 删除的过期条目 (5 条)

1. [2026-02-15] 调试方案：使用 curl 测试 API
   → 原因：引用文件已删除，方案过时

2. [2026-02-20] 临时配置：test_mode=true
   → 原因：临时配置，已超过 30 天

...

### 合并的重复条目 (3 组)

1. 主题：GitHub Token 配置
   - 原条目 1: "设置 GITHUB_TOKEN 环境变量"
   - 原条目 2: "导出 GitHub token 到环境变量"
   → 合并为："设置 GITHUB_TOKEN 环境变量（用于 GitHub API 调用）"

...

### 转换的相对日期 (8 条)

1. "昨天配置的 SSH" → "2026-04-02 配置的 SSH"
2. "上周安装的 skill" → "2026-03-27 安装的 skill"
...

## 📁 文件变更

- MEMORY.md: 245 行 → 178 行
- memory/index.json: 已重建
- memory/archive.md: 新增 5 条归档

## ✅ 整理完成

下次自动整理时间：2026-04-04 18:00 (或新增 5 个会话后)
```

---

## 🔄 与 autodream-core 的区别

| 特性 | autodream-memory | autodream-core |
|------|------------------|----------------|
| **定位** | OpenClaw 专用子代理 | 通用记忆整理引擎 |
| **安装方式** | skillhub/clawhub 一键安装 | 需要 Python 环境 |
| **配置** | 零配置，开箱即用 | 需要手动配置 |
| **触发方式** | 自动定时任务 + 手动 | 仅手动或自定义 |
| **报告** | Markdown 可视化报告 | JSON + 可选报告 |
| **适用人群** | 普通用户 | 开发者/高级用户 |
| **扩展性** | 固定功能 | 可自定义适配器 |

### 推荐使用

- **普通用户** → 选择 `autodream-memory`（简单、开箱即用）
- **开发者** → 选择 `autodream-core`（灵活、可扩展）
- **两者都用** → 完全可以！`autodream-memory` 底层使用 `autodream-core` 引擎

---

## ❓ 常见问题

### Q1: 安装后多久会自动运行？

**A:** 满足以下任一条件即触发：
- 距离上次整理 > 24 小时
- 新增会话数 > 5 个

### Q2: 如何关闭自动运行？

**A:** 删除或注释掉 cron 任务：

```bash
# 编辑 crontab
crontab -e

# 注释掉 autodream 相关行
# 0 */24 * * * python3 /path/to/autodream_cycle.py
```

### Q3: 整理会删除重要记忆吗？

**A:** 不会。AutoDream 采用保守策略：
- 只删除明确过期（> 30 天）且无引用的条目
- 所有操作都有备份
- 可通过 `--dry-run` 预览

### Q4: 如何恢复被删除的条目？

**A:** 三种方式：

```bash
# 1. 从备份恢复
cp MEMORY.md.backup.20260403 MEMORY.md

# 2. 从归档查看
cat memory/archive.md

# 3. 查看整理报告
cat memory/dream-report-*.md
```

### Q5: 支持自定义整理规则吗？

**A:** 可以。编辑 `config/config.json` 调整参数：

```json
{
  "stale_days": 60,        // 改为 60 天过期
  "merge_threshold": 0.9,  // 提高合并阈值
  "max_memory_lines": 300  // 增加行数限制
}
```

### Q6: 整理运行失败怎么办？

**A:** 检查以下步骤：

```bash
# 1. 查看详细错误日志
python3 scripts/autodream_cycle.py --workspace . --force --verbose

# 2. 检查 Python 版本
python3 --version  # 需要 3.8+

# 3. 检查文件权限
ls -la ~/.openclaw/workspace-research/memory/

# 4. 查看锁文件（如有）
cat ~/.openclaw/workspace-research/memory/.autodream.lock
```

### Q7: 可以多个工作区共用吗？

**A:** 可以。每个工作区独立配置：

```bash
# 工作区 A
python3 scripts/autodream_cycle.py --workspace /path/to/workspace-a --force

# 工作区 B
python3 scripts/autodream_cycle.py --workspace /path/to/workspace-b --force
```

---

## 📝 更新日志

### v1.0.1 (2026-04-02)

- ✅ 隐私审计通过
- ✅ 无 API 密钥或个人信息泄露
- ✅ 四阶段记忆整理流程

### v1.0.0 (2026-04-02)

- 🎉 首次发布
- 四阶段整理流程
- 相对日期转换
- 过期条目检测
- 矛盾条目检测
- MEMORY.md 索引优化

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

- **Bug 报告**: https://github.com/Bigkingcn/autodream-memory/issues
- **功能建议**: https://github.com/Bigkingcn/autodream-memory/discussions
- **代码贡献**: https://github.com/Bigkingcn/autodream-memory/pulls

---

## 📄 许可证

MIT License — 详见 [LICENSE](LICENSE) 文件

---

## 🔗 相关链接

- **GitHub**: https://github.com/Bigkingcn/autodream-memory
- **SkillHub**: https://clawhub.ai/skills/autodream
- **autodream-core**: https://github.com/Bigkingcn/autodream-core
- **OpenClaw 文档**: https://docs.openclaw.ai

---

**Built with ❤️ by 無生滅 (Bigkingcn)**

*Last updated: 2026-04-03*

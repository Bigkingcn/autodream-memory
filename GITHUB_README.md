# autodream-memory

AutoDream - Automatic memory consolidation sub-agent for OpenClaw agents.

## Features

- **4-Phase Consolidation**: Orientation → Gather Signal → Consolidation → Prune and Index
- **Auto Trigger**: Runs after 24h + 5 sessions
- **Manual Trigger**: `--force` flag for immediate run
- **Safety**: Read-only mode, lock file, backup support
- **Reports**: Generates detailed consolidation reports

## Installation

```bash
# From ClawHub
clawhub install autodream-memory

# Manual installation
git clone https://github.com/Bigkingcn/autodream-memory.git
cp -r autodream-memory/skills/autodream /path/to/your/openclaw/workspace/skills/
```

## Quick Start

```bash
# Run once
python3 skills/autodream/scripts/autodream_cycle.py --workspace .

# Setup cron (24h interval)
bash skills/autodream/scripts/setup_24h.sh

# Force run
python3 skills/autodream/scripts/autodream_cycle.py --workspace . --force
```

## Configuration

Edit `skills/autodream/config/config.json`:

```json
{
  "interval_hours": 24,
  "min_sessions": 5,
  "max_memory_lines": 200,
  "backup_enabled": true
}
```

## Comparison with memory-mesh-core

| Feature | autodream-memory | memory-mesh-core |
|---------|------------------|------------------|
| Focus | Single workspace cleanup | Cross-workspace sharing |
| Frequency | 24h + 5 sessions | 12h |
| Output | Markdown + JSON | JSON + GitHub Issue |
| Best for | Personal workspace | Team collaboration |

**Recommendation**: Use both! autodream for daily cleanup, memory-mesh-core for sharing.

## Requirements

- Python 3.8+
- OpenClaw workspace with MEMORY.md

## Changelog

### v1.0.1 (2026-04-02)

- ✅ Privacy audit passed
- No API keys or personal info included
- 4-phase memory consolidation pipeline

### v1.0.0 (2026-04-02)

- Initial release
- 4-phase consolidation pipeline
- Relative date conversion
- Stale entry detection
- Contradiction detection
- MEMORY.md index optimization

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Links

- [ClawHub](https://clawhub.ai/skills/autodream-memory)
- [OpenClaw](https://github.com/openclaw/openclaw)

---

Built with ❤️ by Bigkingcn

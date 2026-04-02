# GitHub 发布指南

## 📦 发布包已准备

**位置**: `/tmp/autodream-memory-github.zip`
**大小**: 约 50KB

---

## 方法 1：使用 GitHub CLI（推荐）

### 安装 GitHub CLI

```bash
# Ubuntu/Debian
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh -y

# 验证安装
gh --version
```

### 登录 GitHub

```bash
gh auth login
```

按提示操作：
1. 选择 GitHub.com
2. 选择 SSH 或 HTTPS
3. 复制 One-Time Code
4. 在浏览器中打开 https://github.com/login/device
5. 粘贴代码并授权

### 创建并发布仓库

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 创建远程仓库
gh repo create autodream-memory --public --source=. --push

# 或者手动操作
git remote add origin git@github.com:Bigkingcn/autodream-memory.git
git branch -M main
git push -u origin main
```

### 创建 Release

```bash
gh release create v1.0.1 \
  --title "v1.0.1 - Initial Release" \
  --notes "AutoDream memory consolidation skill for OpenClaw.

Features:
- 4-phase consolidation pipeline
- Relative date conversion
- Stale entry detection
- MEMORY.md optimization

Privacy: No API keys or personal info included." \
  /tmp/autodream-memory-github.zip
```

---

## 方法 2：使用 Git 命令

### 步骤 1：创建 GitHub 仓库

1. 访问 https://github.com/new
2. Repository name: `autodream-memory`
3. Description: "AutoDream - Automatic memory consolidation for OpenClaw"
4. 选择 Public
5. **不要** 勾选 "Initialize this repository with a README"
6. 点击 "Create repository"

### 步骤 2：配置 SSH（如果没有）

```bash
# 复制公钥
cat ~/.ssh/id_ed25519.pub

# 添加到 GitHub:
# 1. 访问 https://github.com/settings/keys
# 2. 点击 "New SSH key"
# 3. 粘贴公钥
# 4. 点击 "Add SSH key"
```

### 步骤 3：推送代码

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 添加远程仓库（替换 Bigkingcn 为你的 GitHub 用户名）
git remote add origin git@github.com:Bigkingcn/autodream-memory.git

# 重命名分支
git branch -M main

# 推送
git push -u origin main
```

### 步骤 4：创建 Release

1. 访问 https://github.com/Bigkingcn/autodream-memory/releases/new
2. Tag version: `v1.0.1`
3. Release title: `v1.0.1 - Initial Release`
4. 上传 `/tmp/autodream-memory-github.zip`
5. 填写发布说明：
   ```
   AutoDream memory consolidation skill for OpenClaw.

   Features:
   - 4-phase consolidation pipeline
   - Relative date conversion
   - Stale entry detection
   - MEMORY.md optimization

   Privacy: No API keys or personal info included.
   ```
6. 点击 "Publish release"

---

## 方法 3：使用 GitHub Token

### 创建 Token

1. 访问 https://github.com/settings/tokens/new
2. Note: `autodream-publish`
3. Scopes: 勾选 `repo` (Full control of private repositories)
4. 点击 "Generate token"
5. **复制并保存 Token**（只显示一次）

### 使用 Token 推送

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 使用 HTTPS + Token
git remote add origin https://github.com/Bigkingcn/autodream-memory.git
git branch -M main

# 推送时会提示输入用户名和密码
# 用户名：你的 GitHub 用户名
# 密码：刚才创建的 Token（不是 GitHub 登录密码）
git push -u origin main
```

---

## 验证发布

### 检查仓库

访问：https://github.com/Bigkingcn/autodream-memory

### 检查 Release

访问：https://github.com/Bigkingcn/autodream-memory/releases

### 安装测试

```bash
# 克隆仓库
git clone https://github.com/Bigkingcn/autodream-memory.git

# 安装到 OpenClaw
cp -r autodream-memory/skills/autodream /path/to/openclaw/workspace/skills/

# 测试运行
python3 skills/autodream/scripts/autodream_cycle.py --workspace .
```

---

## 仓库结构

```
autodream-memory/
├── README.md             # 项目说明
├── SKILL.md              # 技能定义
├── LICENSE               # MIT 许可证
├── package.json          # NPM 元数据
├── _meta.json            # 技能元信息
├── .gitignore            # Git 忽略规则
├── config/
│   └── config.json       # 配置文件
└── scripts/
    ├── autodream_cycle.py
    ├── setup_24h.sh
    └── ensure_openclaw_cron.py
```

---

## 需要帮助？

### 常见问题

**Q: 提示 "Permission denied (publickey)"**
A: 确保 SSH 公钥已添加到 GitHub: https://github.com/settings/keys

**Q: 提示 "Authentication failed"**
A: 使用 GitHub Token 而不是密码: https://github.com/settings/tokens

**Q: 如何更新已有 Release？**
A: 删除旧 Release 并重新创建，或使用 `gh release edit`

---

## 快速命令总结

```bash
# 1. 配置 Git
git config --global user.name "Bigkingcn"
git config --global user.email "bigkingcn@users.noreply.github.com"

# 2. 创建仓库并推送
cd /root/.openclaw/workspace-research/skills/autodream
git remote add origin git@github.com:Bigkingcn/autodream-memory.git
git branch -M main
git push -u origin main

# 3. 创建 Release
gh release create v1.0.1 --title "v1.0.1" --notes "Initial release" /tmp/autodream-memory-github.zip
```

---

**发布包位置**: `/tmp/autodream-memory-github.zip`
**Git 仓库**: `/root/.openclaw/workspace-research/skills/autodream/`

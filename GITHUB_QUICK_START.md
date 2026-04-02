# GitHub 发布 - 需要用户协助

## 当前状态

✅ 已完成：
- Git 仓库初始化
- SSH 密钥生成
- gh CLI 安装
- 发布包准备 (`/tmp/autodream-memory-github.zip`)

⏳ 需要用户操作：
- GitHub 认证（需要浏览器确认）
- 创建仓库
- 推送代码

---

## 快速发布（推荐）

### 步骤 1：在 GitHub 创建仓库

1. 访问：https://github.com/new
2. Repository name: `autodream-memory`
3. Description: `AutoDream - Automatic memory consolidation for OpenClaw`
4. 选择 **Public**
5. **不要** 勾选 "Initialize this repository with a README"
6. 点击 **Create repository**

### 步骤 2：推送代码

复制以下命令并执行：

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 添加远程仓库（替换 Bigkingcn 为你的 GitHub 用户名）
git remote add origin git@github.com:Bigkingcn/autodream-memory.git

# 或者使用 HTTPS（需要 Token）
# git remote add origin https://github.com/Bigkingcn/autodream-memory.git

# 重命名分支
git branch -M main

# 推送
git push -u origin main
```

### 步骤 3：创建 Release

1. 访问：https://github.com/Bigkingcn/autodream-memory/releases/new
2. Tag version: `v1.0.1`
3. Release title: `v1.0.1 - Initial Release`
4. 上传文件：`/tmp/autodream-memory-github.zip`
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
6. 点击 **Publish release**

---

## 使用 gh CLI（可选）

如果已安装 gh CLI 并认证：

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 创建并推送
gh repo create autodream-memory --public --source=. --push

# 创建 Release
gh release create v1.0.1 \
  --title "v1.0.1 - Initial Release" \
  --notes "AutoDream memory consolidation skill for OpenClaw." \
  /tmp/autodream-memory-github.zip
```

---

## SSH 密钥配置（如使用 SSH 推送）

### 1. 复制公钥

```bash
cat ~/.ssh/id_ed25519.pub
```

输出：
```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOTH9UTfFyC1P0dyM2OaOVif91V0KYczp5aU1HzNzvc7 bigkingcn@users.noreply.github.com
```

### 2. 添加到 GitHub

1. 访问：https://github.com/settings/keys
2. 点击 **New SSH key**
3. Title: `OpenClaw Server`
4. Key type: **Authentication Key**
5. 粘贴上面的公钥
6. 点击 **Add SSH key**

---

## 使用 GitHub Token（备选）

### 创建 Token

1. 访问：https://github.com/settings/tokens/new (classic)
2. Note: `autodream-publish`
3. Scopes: 勾选 `repo` (Full control of private repositories)
4. 点击 **Generate token**
5. **复制 Token**（只显示一次）

### 使用 Token 推送

```bash
cd /root/.openclaw/workspace-research/skills/autodream

# 使用 HTTPS + Token
git remote add origin https://github.com/Bigkingcn/autodream-memory.git
git branch -M main

# 推送（会提示输入用户名和 Token）
git push -u origin main
# 用户名：Bigkingcn
# 密码：刚才创建的 Token
```

---

## 验证发布

### 检查仓库

访问：https://github.com/Bigkingcn/autodream-memory

### 检查 Release

访问：https://github.com/Bigkingcn/autodream-memory/releases

### 安装测试

```bash
# 克隆
git clone https://github.com/Bigkingcn/autodream-memory.git

# 安装
cp -r autodream-memory/skills/autodream /path/to/openclaw/workspace/skills/

# 测试
python3 skills/autodream/scripts/autodream_cycle.py --workspace .
```

---

## 文件位置

- **Git 仓库**: `/root/.openclaw/workspace-research/skills/autodream/`
- **发布包**: `/tmp/autodream-memory-github.zip` (66KB)
- **SSH 公钥**: `~/.ssh/id_ed25519.pub`
- **发布指南**: `skills/autodream/GITHUB_PUBLISH_GUIDE.md`

---

## 需要帮助？

执行以下命令查看 SSH 公钥：
```bash
cat ~/.ssh/id_ed25519.pub
```

执行以下命令获取发布包：
```bash
ls -lh /tmp/autodream-memory-github.zip
```

---

**创建时间**: 2026-04-02 10:25
**技能版本**: 1.0.1

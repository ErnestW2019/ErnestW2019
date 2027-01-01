# ErnestW2019 GitHub 主页 README — 发布指南

## 这是什么原理？

GitHub 有一个「个人主页 README」机制：

1. 创建一个**和用户名完全同名**的公开仓库：`ErnestW2019/ErnestW2019`
2. 仓库根目录放一个 `README.md`
3. GitHub 会自动把这份 `README.md` 显示在你的个人主页 `https://github.com/ErnestW2019` 顶部

你看到的 `triple-mu/README.md` 就是同一个机制：那个仓库名是 `triple-mu`，所以 `README.md` 会出现在 `triple-mu` 的主页上。

注意：仓库必须是 **Public**，名字必须**一字不差**，`README.md` 必须在**仓库根目录**。

---

## 本目录已准备好的文件

```
README.md                      # 主页正文
assets/
  hero.svg                     # 顶部动态横幅（渐变标题 + 终端 + 粒子动画）
  wrapped-2026.svg             # 2026 年度数据卡片（11,401 贡献 / 4,454 提交 / 1,284 PR / 116 Issue / 278 活跃天）
  heatmap-2026.svg             # 2026 全年贡献热力图（ErnestW2019 + EeroEternal 合计）
  footprint.svg                # 开源足迹：上游 PR 分布 + EeroEternal 生态数据
  footer.svg                   # 页脚
.github/workflows/snake.yml    # 自动生成贡献贪吃蛇动画的 Action
scripts/build_assets.py        # SVG 生成脚本（可改数据/配色后重新生成）
scripts/data/*.json            # 2026 贡献原始数据
```

---

## 发布方式（三选一）

### 方式 A：网页操作（不需要命令行）

1. 打开 https://github.com/new
2. **Repository name** 填 `ErnestW2019`（必须和用户名一致），选择 **Public**，不要勾选 "Add a README file"，点击 **Create repository**
3. 在新仓库页面点击 **uploading an existing file**
4. 把本目录的 `README.md` 和 `assets` 文件夹拖进去，填写 commit message，点击 **Commit changes**
5. 配置贪吃蛇 Action（可选但很酷）：
   - 仓库页点击 **Add file → Create new file**
   - 文件名填 `.github/workflows/snake.yml`
   - 把本目录 `.github/workflows/snake.yml` 的内容复制进去，提交
   - 打开仓库的 **Actions** 标签，允许 workflows，手动点一次 **Generate Contribution Snake**；等它变绿后，主页就会显示贪吃蛇
6. 打开 `https://github.com/ErnestW2019` 查看效果（可能需要等 1~2 分钟刷新缓存）

### 方式 B：命令行推送（推荐，一次性完成）

先在 GitHub 网页创建空仓库 `ErnestW2019/ErnestW2019`（Public，不初始化 README），然后在本目录执行：

```bash
cd /home/ernest/github-profile
./push.sh git@github.com:ErnestW2019/ErnestW2019.git
# 或者用 HTTPS（会要求输入用户名 + PAT）：
# ./push.sh https://github.com/ErnestW2019/ErnestW2019.git
```

也可以手动执行：

```bash
cd /home/ernest/github-profile
git init -b main
git add .
git commit -m "feat(profile): add custom GitHub profile README"
git remote add origin git@github.com:ErnestW2019/ErnestW2019.git
git push -u origin main
```

推送完成后，在仓库 **Actions** 里启用 workflows 并手动运行一次 `Generate Contribution Snake`。

### 方式 C：让我直接帮你推送

本机现有的 SSH key 没有 `ErnestW2019` 的写权限，所以目前不能直接推。
如果你愿意，可以给我一个 **fine-grained PAT**（只勾选 `ErnestW2019/ErnestW2019` 仓库的 Contents: Read and write，或 classic token 的 `repo` 权限），我就可以直接创建仓库、推送文件并触发 Action。

---

## 同步改一下个人资料设置（可选但建议）

进入 https://github.com/settings/profile ：

- **Bio**：`AI Infra · LLM Inference · Ascend NPU · vLLM / Cache-DiT contributor`
- **Website**：`https://ernestw2019.github.io/AscendAIInfra/`
- **Location**：`Chengdu`（已有）
- **Pinned repositories**（主页右上角 Customize your pins）：建议置顶
  - `AscendAIInfra`
  - `deepseek-v4-flash-offload`
  - `dsh-unwrapped`
  - `PMP_ModSort`
  - 如果允许置顶 fork：`vllm-omni`、`cache-dit`

---

## 以后怎么更新 2026 数据卡片？

修改 `scripts/build_assets.py` 里的数据（或更新 `scripts/data/*.json`），然后：

```bash
cd /home/ernest/github-profile
python3 scripts/build_assets.py
git add assets && git commit -m "chore: refresh 2026 stats" && git push
```

热力图和年度卡片会重新生成；streak 卡片和贪吃蛇会自动更新。

---

## 其他「不用自己写」的方案（供了解）

如果你以后想偷懒，也可以用这些自动生成工具：

| 工具 | 用途 |
| :--- | :--- |
| [ProfileMe.dev](https://www.profileme.dev/) | 表单式生成酷炫 README（横幅、徽章、统计卡片） |
| [GitHub Profile README Generator](https://rahuldkjain.github.io/gh-profile-readme-generator/) | 勾选技能/社交链接自动生成 Markdown |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | GitHub Action 自动生成信息量很大的统计 SVG（语言、活动、话题等） |
| [github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards) | Action 自动生成多张统计卡片 |
| [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg) | 打字机动画（本 README 已用） |
| [streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats) | 连续贡献卡片（本 README 已用） |
| [Platane/snk](https://github.com/Platane/snk) | 贡献贪吃蛇动画（本 README 的 Action 已用） |

本目录方案的好处是：**核心视觉（横幅、年度数据、热力图、开源足迹）全部是本地生成的 SVG**，不依赖第三方 Vercel 服务，不容易挂掉，而且和你的 2026 年度总结视频风格一致。

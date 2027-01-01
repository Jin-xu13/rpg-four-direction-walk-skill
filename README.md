# RPG Four-Direction Walk Skill / 四向 RPG 行走动画 Skill

A reusable Agent Skill for generating coherent four-direction 2D RPG walking animations: motion reference → timestamped key poses → white-box → approved character art → layered sprites → game-scale QA. It is **not** an automatic character-image generator.

![Original schematic four-direction preview / 原创四向示意](examples/preview.gif)

## Quick start / 安装使用

Install Python 3.10+ and Pillow (only for the helper scripts). The skill itself works with your existing licensed reference footage and art tools.

Install by cloning this repository into your agent’s skill directory (or download and unpack the ZIP). Current [Codex skill discovery documentation](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) specifies `$HOME/.agents/skills` for personal skills and `.agents/skills` within a project for repository skills. Use one location, not both.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Jin-xu13/rpg-four-direction-walk-skill.git "$HOME/.agents/skills/rpg-four-direction-walk"
cd "$HOME/.agents/skills/rpg-four-direction-walk"
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
git clone https://github.com/Jin-xu13/rpg-four-direction-walk-skill.git "$HOME/.agents/skills/rpg-four-direction-walk"
Set-Location "$HOME/.agents/skills/rpg-four-direction-walk"
```

Alternatively, ask Codex's built-in `$skill-installer` to install the repository root under the name `rpg-four-direction-walk`; follow your installed client's instructions. Some existing clients use `~/.codex/skills`; do not duplicate the same skill in both directories. Check the Skills sidebar or `/skills` after installation, restart Codex if it is not visible. Invoke `$rpg-four-direction-walk` or ask “请按照四向 RPG 行走 Skill，用我的已定角色底模先做一个方向的动作样板，参考视频、关键姿势、白模、地图脚点逐项验收。”.

```sh
python -m pip install -r requirements.txt
python scripts/make_demo.py --out demo
python scripts/check_walk.py demo/manifest.json --report demo/qa.json
```

The synthetic example is original schematic geometry, not production art. It exercises four directional previews, fixed canvas/anchor, timed phases, same-renderer layer recomposition and annotated planted-foot compensation. See the usage reference for real inputs and limitations. Open `demo/preview.gif` to inspect the demonstration.

A production result requires actual visual review and runtime evidence. The script cannot guarantee natural movement, correct feet annotations, exact cross-app RGBA, a four-direction image generator, or device performance.

The repository's original skill text/code/synthetic example are released under MIT. Your own character files, clips and third-party assets remain under their respective rights.

## 中文使用流程

1. 准备已确认的角色底模、可用的连续走路参考与项目画面透视；在聊天中说明想先测试哪个方向。
2. Skill 先从参考中定位支撑、交错、换足、回归关键姿势，再制作同投影白模。
3. 样板确认后，才逐方向制作正式角色帧与可复用的腿部层；不能将左右不对称的角色机械镜像。
4. 按关键帧实际支撑脚、世界坐标与步频验收，并观看真实地图倍率的预览。技术检查和人工视觉签收必须分开。

示意图为本仓库自制的几何模型，非真实游戏实录、不代表一次生成即可通过生产验收。

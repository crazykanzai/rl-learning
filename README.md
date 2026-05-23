# RL Learning

这个仓库用于系统学习强化学习，当前阶段重点是表格型强化学习：

- FrozenLake 随机智能体
- Q-learning
- SARSA
- 自定义 GridWorld
- 实验曲线与学习笔记

## 本地环境

推荐使用虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

验证第一个示例：

```powershell
python .\src\frozenlake_random.py
```

## 目录结构

```text
notebooks/  # 交互式实验笔记
src/        # 可复用代码和脚本
notes/      # 每周学习笔记
```


# 23 · Representation drift after fine-tuning

**微调后的表征漂移**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#23) · Python 3.12 · Standard library · 标准库

两个检查点对每个测试问题都给出相同答案。把旧探针直接移过去，准确率却从 100% 变成了 50%。什么样的坐标变换能解释这次下降？

Two checkpoints agree on every test answer. A probe transferred from the first to the second drops from 100% to 50% accuracy. Which change in coordinates could explain the drop?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO coefficient`。锚点的输入列互相正交。求输出列 y 沿输入列 col 的最小二乘系数。 将 `todo("coefficient")` 替换为你的表达式。

Find `# TODO coefficient` in `lab.py`. The input columns are orthogonal. Compute the least-squares coefficient of output y along column col. Replace `todo("coefficient")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

改变锚点的尺度，重新检查映射和探针准确率。

Rescale the anchors. Inspect the map and probe accuracy again.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```

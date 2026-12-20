# Research Problem-Solving Loop｜解题回环

一套面向开放性科研、工程、建模与竞赛问题的可执行 Skill。

它不是“多想几个方案”的泛泛建议，而是一条完整回环：

1. 先读懂题目、主语、资源与评分系统；
2. 区分事实、假设、有限推断与未知；
3. 建立多个可竞争假设；
4. 用最便宜、信息增益最高的实验区分它们；
5. 尽快获得第一份诚实、可复现的结果；
6. 在需要时切换公式、图形、数值、物理和几何表示；
7. 让多个 agent 按正交假设分工，而不是重复投票；
8. 区分科学失败、实现失败、环境失败和提交失败；
9. 早期打通原生求解、验证、提交、评分与读回；
10. 稳定后及时冻结，并把经验回流为可复用知识。

## 适用场景

- 科学计算与科研竞赛；
- 开放性工程问题；
- 多模型／多 Agent 解题；
- 有外部评测器、运行环境或正式提交链的任务；
- 容易把规则、资源主语、失败类型或平台状态读错的问题。

不用于一步机械操作，也不替代医学、法律、安全等领域的专业终审和外部副作用授权。

## 内容

- `SKILL.md`：完整触发条件、解题流程、验收门、红线和 gotchas；
- `assets/problem-solving-packet.md`：一次任务的工作包模板；
- `scripts/check_packet.py`：工作包结构检查器；
- `tests/test_check_packet.py`：检查器自测。

## 安装到 LingTai

```bash
git clone https://github.com/runyuan-wang/research-problem-solving-loop-skill \
  .library/custom/research-problem-solving-loop
```

然后让当前 Agent 重建技能目录：

```text
context(action="rebuild", input={}, reasoning="rescan installed skills")
```

## 快速使用

```bash
cp assets/problem-solving-packet.md PROBLEM_SOLVING_PACKET.md
# 填写工作包后：
python3 scripts/check_packet.py PROBLEM_SOLVING_PACKET.md
```

检查器只验证结构与未完成标记，不替代科学判断、代码测试或真实外部评分。

## 作者

王润圆（昆明医科大学硕士）× 灵台一心

这套方法来自真实科研解题与 Agent 协作复盘，并被去除具体平台、账号和私有项目信息后整理为通用 Skill。

## License

Original content that the author has rights to license is available under **MIT + NO CLAUDE (MITNC-1.0)** ([LICENSE](LICENSE), `LicenseRef-MITNC-1.0`). This is a source-available license, not OSI-approved open source. Third-party materials, separately licensed components, and rights already granted under earlier versions retain their existing terms.

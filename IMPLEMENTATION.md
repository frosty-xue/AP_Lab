# 实现说明（v1.0）

## 架构与设计变更

前期设计采用 Streamlit + Plotly + Python。实现阶段改为 Python 标准库 HTTP 服务 + 原生 HTML/CSS/JavaScript/SVG 图表，减少安装负担，保证没有网络的课堂环境也能运行基础功能。服务仅绑定 127.0.0.1；这不是面向公网的生产服务器。算法层、应用层与表现层保持解耦。OR-Tools CP-SAT 模块仍采用真实 CP-SAT API，需要额外安装。

```text
Browser UI (5 pages)
    │ JSON HTTP API
    ▼
ui/api.py (parameter validation)
    ├── Solver Service ── BaseSolver → 4 concrete strategies
    ├── Cell Evaluator ── Polynomial / PolynomialConstraint
    ├── Density Engine ── Candidate Generator / Budget / Score
    └── Experiment Service ── JSON + CSV
```

## 关键算法

1. AP 检测使用排序、哈希集合；独立于求解器的超边位掩码实现。
2. 精确搜索：暴力枚举位掩码，回溯使用超边索引和剩余元素上界剪枝。超时时使用尚未探索节点的上界。三进制构造提供初始可行解。
3. 贪心：自然顺序、逆序、随机重启。固定随机种子；实际完成轮数受时间限制影响。
4. CP-SAT：每个整数建立布尔变量，每条 k-AP 约束为选中数至多 k-1，最大化选中数。单工作线程，返回状态及保守上界。
5. 胞腔：使用 Fraction 精确运算，逐层求出唯一候选整数坐标，再比较残差宽度。后层只允许引用前层坐标。
6. 密度增量：候选策略按类别轮转，每轮分配总评估预算；所有候选从当前区域过滤而来。使用正增益、正评分、最低保留比例和累计损失限制选择区域。新胞腔块内坐标局部编号，旧约束通过集合交集保留；并非论文全局坐标结构的完整实现。
7. RQ1 在相同 N、k、时间预算下比较算法；RQ2 对 E1–E4 使用相同总评估预算，但实际候选数、候选顺序和成本不同；RQ3 使用全体整数、2 的幂、三进制构造和 Bernoulli 随机前缀。不同 N 的独立最优集合不作为无限集合部分和；本版未将独立贪心/最优集合混入 RQ3 前缀曲线。

## 验证记录

- Python 3.13.5 环境：48 项 pytest 通过，3 项 CP-SAT 测试因未安装依赖而跳过。
- Node.js JavaScript 语法检查与 Python compileall 通过。
- HTTP 冒烟：真实本地 HTTP GET 请求静态资源，POST 求解器请求返回 r3(10)=5。
- Chromium/Playwright 交互测试：集合点击冲突高亮、回溯求解、多项式求值、密度迭代滑块出现、实验加载及实时倒数和实验均通过。当前环境浏览器策略限制直接导航 localhost，故交互测试用内联实际静态页面并将 fetch 桥接到真实 Python dispatch；HTTP 传输单独验证。未宣称完成真实网络连接下的完整端到端浏览器测试。
- 网络 DNS 不可用，无法安装 OR-Tools；CP-SAT 已编码，未在本环境实测。基准文件相应条目标记 DEPENDENCY_MISSING。
- P1 扩展：实现了理论曲线和实验 JSON 导入导出；密度增量历史可逐步查看。未实现完整的回溯搜索树动画、Behrend 构造、原论文高阶傅里叶分析和完整数学证明。

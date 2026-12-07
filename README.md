# AP-Lab · 等差数列极值问题实验平台

基于 OpenAI 论文 [Quasipolynomial Bounds for Arithmetic Progressions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf) 的课程代码项目。

将无等差数列集合的极值问题建模为组合优化问题，并提供一维三角多项式胞腔与密度增量的计算实验。软件不是原论文数学证明的完整复现。

## 1. 快速运行（Windows / Linux / macOS）

需要 Python 3.10 或以上，以及现代浏览器。**基础功能无需 pip 安装、无需联网。**

解压后，在 AP-Lab 文件夹打开终端，执行：

```bash
python app.py
```

Windows 可双击 `start.bat`。程序自动打开浏览器，地址为 `http://127.0.0.1:8501`。如果没有自动打开，手动访问即可。关闭终端或按 Ctrl+C 停止程序。如果端口占用：

```bash
python app.py --port 8502
```

若 Windows 的 Python 命令是 `py`，请使用 `py -3 app.py`；Linux/macOS 也可使用 `python3 app.py`。

### 安装 CP-SAT（可选，建议课堂演示前安装）

推荐 Python 3.11 或 3.12，安装与平台匹配的 OR-Tools：

```bash
python -m pip install -r requirements.txt
python app.py
```

安装成功后侧栏会显示 CP-SAT 已安装。未安装时仍可运行其他三种求解算法及全部其余页面；选择 CP-SAT 时会提示安装依赖，不会用其他算法冒充 CP-SAT。

## 2. 功能与演示

| 页面 | 实现功能 | 推荐现场操作 |
| --- | --- | --- |
| 集合检测 | 自定义集合、点击数字、随机生成、三进制构造、k-AP 枚举和高亮 | 默认合法集合中点击 3，观察冲突 |
| 极值求解 | 暴力枚举、分支限界回溯、随机化贪心、CP-SAT；输出上下界和状态 | N=10，k=3，Backtracking，最优值 5 |
| 多项式胞腔 | 编辑 1–8 层约束、前序坐标依赖、精确有理数计算、逐层过滤 | 默认 N=40，两层约束，查看保留元素和坐标 |
| 密度增量 | E1–E4 候选策略、评分、规模和候选预算、迭代历史与区域滑块 | 默认 N=81，E4，运行并拖动迭代滑块 |
| 实验分析 | RQ1 求解器对比、RQ2 区域搜索、RQ3 集合密度和倒数和、假设理论界、实测数据加载、JSON 导入导出 | 先加载随包数据，再进行实时小规模实验 |

### 数学公式的输入方式

多项式示例：`1/8*x^2`、`1/5*x+1/5*b1`、`-1/4*x+2`。系数支持整数、有限小数和分数；乘号必须显式写出，指数使用 `^` 或 `**`。中心、宽度填写 `0`、`1/8` 等有理数。只允许 x 和前层坐标 b1、b2 等，宽度满足 0 ≤ w < 1/2，总次数不超过 6。解析器不执行用户输入的 Python 代码。

## 3. 目录结构

```text
AP-Lab/
├── app.py                    # 本地 HTTP 服务入口
├── start.bat                 # Windows 启动脚本
├── requirements.txt          # 可选 OR-Tools 依赖
├── requirements-dev.txt      # 测试依赖
├── aplab/
│   ├── domain/               # AP 检测、数据模型、多项式解析
│   ├── solvers/              # 四种求解策略及统一接口
│   ├── generators/           # 随机与三进制集合生成
│   ├── cells/                # 多项式胞腔、求值与候选生成
│   ├── density/              # 密度增量、评分和预算
│   ├── services/             # 求解调度和实验组织
│   └── analysis/             # 理论界形式与倒数和
├── ui/
│   ├── api.py                # 请求验证、应用服务接口
│   └── static/               # HTML、CSS、JS、SVG 图表
├── experiments/
│   ├── run_benchmarks.py     # 实测数据生成入口
│   └── results/             # JSON、CSV、测试记录
├── tests/                    # 单元、差分、性质与 API 测试
└── IMPLEMENTATION.md         # 实现说明与设计变更
```

## 4. 自动化测试与实验复现

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m experiments.run_benchmarks
```

安装 OR-Tools 后，CP-SAT 的测试与基准也会运行。基准命令覆盖 `experiments/results/benchmark.json` 和三个 CSV。预存数据为本次实际执行结果，使用随机种子 42；耗时为单次运行，不代表统计平均值。不同机器的耗时和受时间限制的搜索解可能不同。

## 5. 结果解释

- `OPTIMAL`：已通过完整搜索或可靠上下界证明最优。
- `FEASIBLE`：得到合法集合但未证明最优；贪心默认属于此类。
- `TIME_LIMIT`：时间预算耗尽，返回已知合法集合及保守上界。
- `DEPENDENCY_MISSING`：实验表中表示未安装 OR-Tools，未实际运行该算法。
- 所有求解器返回的集合通过独立 AP 检测器验证。最优性差距定义为 (上界−下界)/max(1,上界)。
- 时间限制针对主要搜索；预处理、模型构造和独立验证可能产生额外时间。不要将其理解为严格的端到端硬截止时间。
- 理论界曲线使用用户假设的 C、c、ε，仅展示函数形式，不是论文给出的数值界。
- 密度增量为有限候选启发式搜索，区域保留并不意味着原论文的定量条件得到满足。
- 倒数和曲线使用一致的集合前缀，不用有限数据证明收敛或发散。

## 6. 交付范围

本压缩包为课程要求中的“实现项目（Code）”部分。描述文档和正式设计文档需按课程要求单独整理。无需将虚拟环境、第三方依赖或 Python 缓存放入最终提交包。

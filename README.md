# python-learning 🐍

Python 学习笔记和练习代码。

## 📂 目录结构

```
python-learning/
├── 01_basics/          # 基础语法
├── 02_data_structures/ # 数据结构（列表、字典、集合）
├── 03_functions/       # 函数与模块
├── 04_oop/             # 面向对象
├── 05_file_io/         # 文件读写
├── 06_libraries/       # 常用库（numpy/pandas/matplotlib）
├── exercises/          # 练习题
└── notes/              # Markdown 笔记
```

## 🎯 学习路线（建议顺序）

### 第 1 阶段：基础语法（1-2 周）
- [x] 变量、数据类型、运算符
- [ ] 条件判断、循环
- [ ] 列表、字典、字符串操作
- [ ] 函数定义和调用

### 第 2 阶段：进阶（2-3 周）
- [ ] 文件读写
- [ ] 异常处理
- [ ] 面向对象（类、对象）
- [ ] 模块和包

### 第 3 阶段：常用库（按需学）
- [ ] **numpy** — 数值计算
- [ ] **pandas** — 数据表格处理
- [ ] **matplotlib** — 画图
- [ ] **scipy** — 科学计算

## 📚 推荐资源

- [廖雪峰 Python 教程](https://www.liaoxuefeng.com/wiki/1016959663602400)（中文，新手友好）
- [Python 官方教程](https://docs.python.org/zh-cn/3/tutorial/)
- 《Python 编程：从入门到实践》（Eric Matthes）— 经典入门书
- [Real Python](https://realpython.com/)（英文，进阶）

## 💡 学习方法建议

1. **不要只看不练** — 每学一个知识点立刻写代码
2. **写注释** — 解释自己写的每段代码做什么
3. **错了别怕** — 报错是最好的老师
4. **做小项目** — 学完基础就拿小项目练手（参考 my-games 仓库）

## 🛠️ 环境配置

```bash
# 安装 Miniconda 后
conda create -n learning python=3.11
conda activate learning
pip install numpy pandas matplotlib jupyter
```

启动 Jupyter Notebook（适合学习时交互式运行）：
```bash
jupyter notebook
```

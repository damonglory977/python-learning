"""
第 3 课：用户输入

知识点：
- input() 函数：从用户键盘读取一行输入（结果是字符串）
- 数字计算前需要用 int() 或 float() 转换类型
"""

# 简单输入
name = input("请输入你的名字：")
print(f"你好，{name}！")

# 输入数字（注意要转换类型！）
age_str = input("请输入你的年龄：")
age = int(age_str)  # 字符串 -> 整数
print(f"你 {age} 岁，10 年后是 {age + 10} 岁")

# 简单计算器示例
print("\n===== 简单计算器 =====")
a = float(input("输入第一个数："))
b = float(input("输入第二个数："))
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} × {b} = {a * b}")
if b != 0:
    print(f"{a} ÷ {b} = {a / b}")
else:
    print("除数不能为 0")

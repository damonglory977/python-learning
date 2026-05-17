"""
第 2 课：变量和数据类型

知识点：
- 变量：用一个名字保存数据
- 常见数据类型：int（整数）、float（小数）、str（字符串）、bool（真假）
"""

# ===== 整数 int =====
age = 22
year = 2026
print(f"年龄：{age}，年份：{year}")

# ===== 浮点数 float（小数）=====
height = 1.75
pi = 3.14159
print(f"身高：{height} 米，π = {pi}")

# ===== 字符串 str =====
name = "小明"
school = "土木工程学院"
print(f"姓名：{name}，学院：{school}")

# ===== 布尔值 bool（真/假）=====
is_student = True
is_teacher = False
print(f"是学生吗？{is_student}，是老师吗？{is_teacher}")

# ===== 查看类型 =====
print(f"\nage 的类型：{type(age)}")
print(f"height 的类型：{type(height)}")
print(f"name 的类型：{type(name)}")
print(f"is_student 的类型：{type(is_student)}")

# ===== 类型转换 =====
num_str = "100"
num_int = int(num_str)  # 字符串 -> 整数
print(f"\n字符串 '{num_str}' 转换为整数：{num_int}，可以做加法：{num_int + 5}")

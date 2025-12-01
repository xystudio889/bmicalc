import tkinter as tk
from tkinter import messagebox
import bmicalc

def is_digit(char):
    '''
    判断一个字符是否为数字或小数点
    '''
    for c in char:
        if not (c.isdigit() or c == '.'):
            return False
    return True

def calculate():
    height = height_entry.get()
    weight = weight_entry.get()
    
    # 身高检查
    if is_digit(height):
        messagebox.showerror('错误', '请输入一个正数的身高！')
        return
    
    # 体重检查
    if is_digit(weight):
        messagebox.showerror('错误', '请输入一个正数的体重！')
        return

    # 二次检查身高
    try:
        height = float(height)
    except ValueError:
        messagebox.showerror('错误', '请输入一个正数的身高！')
        return
    
    # 二次检查体重
    try:
        weight = float(weight)
    except ValueError:
        messagebox.showerror('错误', '请输入一个正数的体重！')
        return
    
    # 计算BMI
    bmi = bmicalc.bmi_calc(height, weight)
    result_label.config(text='你的BMI为：' + str(bmi))

# 初始化GUI界面
root = tk.Tk()
root.geometry('175x180')
root.title('BMI计算器')

# 定义输入框
height_entry = tk.Entry(root, width=10)
weight_entry = tk.Entry(root, width=10)

# 定义输入框提示文本
height_label = tk.Label(root, text='身高(m):')
weight_label = tk.Label(root, text='体重(kg):')

# 定义计算按钮
calculate_button = tk.Button(root, text='计算', command=calculate, width=5)

# 定义结果显示
result_label = tk.Label(root, text='你的BMI为：')

# 布局
height_label.grid(row=0, column=0, padx=10, pady=10)
height_entry.grid(row=0, column=1, padx=10, pady=10)
weight_label.grid(row=1, column=0, padx=10, pady=10)
weight_entry.grid(row=1, column=1, padx=10, pady=10)
calculate_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

# 启动GUI界面
root.mainloop()
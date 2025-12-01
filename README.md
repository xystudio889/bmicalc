# Bmi计算器
## 介绍
这是一个简单的BMI计算器，可以根据用户输入的身高和体重，计算并显示其BMI值。
bmi计算公式:
$$BMI = \frac{体重}{身高^2}$$
其中,身高单位为m, 体重单位为kg。

## 使用方法
- Gui版本:
- - 打开Gui版本的Bmi计算器，输入自己的身高和体重，点击计算按钮，即可得到BMI值。
- 命令行版本:
- 1. 打开命令行
- 2. 输入命令，命令格式见下文
- python库版本:
- 1. pip安装:`pip install bmi_healthy_calculator`
- 2. 使用bmicalc库，代码接口见下文

## 命令行版本
命令格式:
```bash
bmicalc [身高] [体重]
```

## 代码接口
```python
from bmicalc import calc

# 计算BMI值
bmi = calc(height, weight) # 请替换height和weight为实际的身高和体重
print("您的BMI值为:", bmi)
```
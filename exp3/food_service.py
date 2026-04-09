import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. 定义输入变量（服务、食物：0-10分）和输出变量（小费：0-100%）
service = ctrl.Antecedent(np.arange(0, 11, 1), 'service')
food = ctrl.Antecedent(np.arange(0, 11, 1), 'food')
tip = ctrl.Consequent(np.arange(0, 101, 1), 'tip')

# 2. 自动/手动定义隶属度函数 (根据图3.2, 3.3)
# 我们手动定义以匹配图片中的形状
service['poor'] = fuzz.trapmf(service.universe, [0, 0, 1, 4])
service['good'] = fuzz.trimf(service.universe, [1, 5, 9])
service['excellent'] = fuzz.trapmf(service.universe, [6, 9, 10, 10])

food['poor'] = fuzz.trapmf(food.universe, [0, 0, 1, 4])
food['good'] = fuzz.trimf(food.universe, [1, 5, 9])
food['excellent'] = fuzz.trapmf(food.universe, [6, 9, 10, 10])

# 定义输出变量小费的级别 (根据图2-2)
tip['low'] = fuzz.trimf(tip.universe, [0, 15, 30])
tip['mid'] = fuzz.trimf(tip.universe, [25, 45, 65])
tip['high'] = fuzz.trimf(tip.universe, [60, 75, 90])
tip['highest'] = fuzz.trimf(tip.universe, [80, 95, 100])

# 3. 建立模糊规则 (对应图片中的 1-4 条)
rule1 = ctrl.Rule(service['poor'] | food['poor'], tip['low'])
rule2 = ctrl.Rule(service['good'] | food['good'], tip['mid'])
rule3 = ctrl.Rule(service['excellent'] | food['excellent'], tip['high'])
rule4 = ctrl.Rule(service['excellent'] & food['excellent'], tip['highest'])

# 4. 建立控制系统
tipping_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4])
tipping = ctrl.ControlSystemSimulation(tipping_ctrl)

# 5. 测试：输入不同的评价因素
# 场景：服务很好（9分），食物也很好（8.5分）
tipping.input['service'] = 9.0
tipping.input['food'] = 8.5

# 执行推理
tipping.compute()

print(f"推荐支付的小费等级数值为: {tipping.output['tip']:.2f}")

# 6. 可视化结果
tip.view(sim=tipping)
plt.show()

# 生成曲面数据
x, y = np.meshgrid(np.linspace(0, 10, 20), np.linspace(0, 10, 20))
z = np.zeros_like(x)

for i in range(20):
    for j in range(20):
        tipping.input['service'] = x[i, j]
        tipping.input['food'] = y[i, j]
        tipping.compute()
        z[i, j] = tipping.output['tip']

# 绘制 3D 曲面
from mpl_toolkits.mplot3d import Axes3D
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(x, y, z, cmap='viridis')
ax.set_xlabel('Service')
ax.set_ylabel('Food')
ax.set_zlabel('Tip')
plt.title('Fuzzy Control Surface')
plt.show()
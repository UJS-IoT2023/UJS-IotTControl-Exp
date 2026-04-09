import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# --- 1. 定义输入输出变量的定义域 (Universe) ---
temp = ctrl.Antecedent(np.arange(0, 41, 1), 'water_temp')        # 水温 0-40度
amount = ctrl.Antecedent(np.arange(0, 6, 1), 'cloth_amount')     # 衣量 0-5kg
fabric = ctrl.Antecedent(np.arange(0, 101, 1), 'fabric_type')    # 质料(棉含量) 0-100%

flow = ctrl.Consequent(np.arange(0, 11, 1), 'water_flow')        # 水流 0-10
level = ctrl.Consequent(np.arange(0, 31, 1), 'water_level')      # 水位 0-30
wash_time = ctrl.Consequent(np.arange(10, 61, 1), 'wash_time')   # 时间 10-60min

# --- 2. 定义隶属度函数 (根据实验要求采用三角形函数) ---
# 输入量分为 3 级
temp.automf(3, names=['low', 'mid', 'high'])
amount.automf(3, names=['small', 'mid', 'large'])
fabric.automf(3, names=['synthetic', 'mixed', 'cotton']) # 化纤, 混合, 棉织

# 输出量分为 5 级
flow.automf(5, names=['very_weak', 'weak', 'mid', 'strong', 'very_strong'])
level.automf(5, names=['very_low', 'low', 'mid', 'high', 'very_high'])
wash_time.automf(5, names=['very_short', 'short', 'mid', 'long', 'very_long'])

# --- 3. 建立模糊规则库 (根据实验表格逻辑) ---
# 为了简化输入，我们定义一个规则映射逻辑
rules = []

def add_rule(amt, fab, tmp, out_flow, out_level, out_time):
    rules.append(ctrl.Rule(amount[amt] & fabric[fab] & temp[tmp],
                           (flow[out_flow], level[out_level], wash_time[out_time])))

# 这里手动录入表格中的关键逻辑 (示例部分，需补全 27 条)
# 格式: 衣量, 质料, 水温 -> 水流, 水位, 时间

# --- 衣量: 多 (Large) ---
# 棉织品
add_rule('large', 'cotton', 'low', 'very_strong', 'very_high', 'very_long')
add_rule('large', 'cotton', 'mid', 'strong', 'high', 'long')
add_rule('large', 'cotton', 'high', 'strong', 'high', 'long')
# 棉化各半
add_rule('large', 'mixed', 'low', 'strong', 'high', 'long')
add_rule('large', 'mixed', 'mid', 'strong', 'high', 'mid')
add_rule('large', 'mixed', 'high', 'mid', 'high', 'mid')
# 化纤品
add_rule('large', 'synthetic', 'low', 'mid', 'mid', 'mid')
add_rule('large', 'synthetic', 'mid', 'mid', 'mid', 'short')
add_rule('large', 'synthetic', 'high', 'weak', 'mid', 'short')

# --- 衣量: 中 (Mid) ---
# 棉织品
add_rule('mid', 'cotton', 'low', 'strong', 'high', 'long')
add_rule('mid', 'cotton', 'mid', 'strong', 'high', 'long')
add_rule('mid', 'cotton', 'high', 'strong', 'high', 'long')
# 棉化各半
add_rule('mid', 'mixed', 'low', 'mid', 'mid', 'mid')
add_rule('mid', 'mixed', 'mid', 'mid', 'mid', 'mid')
add_rule('mid', 'mixed', 'high', 'mid', 'mid', 'mid')
# 化纤品
add_rule('mid', 'synthetic', 'low', 'weak', 'low', 'short')
add_rule('mid', 'synthetic', 'mid', 'weak', 'low', 'short')
add_rule('mid', 'synthetic', 'high', 'very_weak', 'low', 'short')

# --- 衣量: 少 (Small) ---
# 棉织品
add_rule('small', 'cotton', 'low', 'strong', 'high', 'long')
add_rule('small', 'cotton', 'mid', 'mid', 'high', 'mid')
add_rule('small', 'cotton', 'high', 'mid', 'mid', 'mid')
# 棉化各半
add_rule('small', 'mixed', 'low', 'mid', 'mid', 'short')
add_rule('small', 'mixed', 'mid', 'weak', 'mid', 'short')
add_rule('small', 'mixed', 'high', 'weak', 'mid', 'short')
# 化纤品
add_rule('small', 'synthetic', 'low', 'weak', 'low', 'very_short')
add_rule('small', 'synthetic', 'mid', 'very_weak', 'low', 'very_short')
add_rule('small', 'synthetic', 'high', 'very_weak', 'very_low', 'very_short')

# --- 4. 控制系统构建与仿真 ---
washing_ctrl = ctrl.ControlSystem(rules)
washing_sim = ctrl.ControlSystemSimulation(washing_ctrl)

# --- 5. 模拟一次洗涤任务 ---
# 场景：衣物较多(4.8kg)，质料主要是棉(90%)，水温较低(15度)
washing_sim.input['water_temp'] = 15
washing_sim.input['cloth_amount'] = 4.8
washing_sim.input['fabric_type'] = 90

washing_sim.compute()

# 输出结果
print("--- 模糊推理计算结果 ---")
print(f"推荐水流速度: {washing_sim.output['water_flow']:.2f} cm³/s")
print(f"推荐水位高度: {washing_sim.output['water_level']:.2f} cm")
print(f"推荐洗涤时间: {washing_sim.output['wash_time']:.2f} 分钟")

# --- 6. 可视化分析 ---
fig, (ax0, ax1, ax2) = plt.subplots(nrows=3, figsize=(8, 10))

flow.view(sim=washing_sim, ax=ax0)
level.view(sim=washing_sim, ax=ax1)
wash_time.view(sim=washing_sim, ax=ax2)

plt.tight_layout()
plt.show()
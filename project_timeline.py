#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成项目计划甘特图"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 定义任务数据
tasks = [
    # 个人支付业务
    {"name": "个人支付 - 银行信息梳理", "start": "2025-01-20", "end": "2025-01-28", "color": "#3498db", "category": "个人支付"},
    {"name": "个人支付 - 框架设计 + 研发", "start": "2025-02-01", "end": "2025-03-14", "color": "#3498db", "category": "个人支付"},
    {"name": "个人支付 - 7 家银行对接迁移", "start": "2025-03-15", "end": "2025-03-31", "color": "#3498db", "category": "个人支付"},
    {"name": "个人支付 - 管理台 + 对账", "start": "2025-04-01", "end": "2025-04-30", "color": "#3498db", "category": "个人支付"},
    
    # T05 垫资业务
    {"name": "T05 - 10 家银行迁移 + 优化", "start": "2025-01-15", "end": "2025-01-28", "color": "#2ecc71", "category": "T05 垫资"},
    {"name": "T05 - 新增交通银行", "start": "2025-03-01", "end": "2025-03-07", "color": "#2ecc71", "category": "T05 垫资"},
    
    # 浙商行 SDK
    {"name": "浙商行 - 二步转账方案调整", "start": "2025-03-15", "end": "2025-03-31", "color": "#f39c12", "category": "浙商行 SDK"},
    
    # T0 垫资业务
    {"name": "T0 - 框架建设", "start": "2025-05-01", "end": "2025-05-31", "color": "#9b59b6", "category": "T0 垫资"},
    {"name": "T0 - 垫资行对接迁移", "start": "2025-06-01", "end": "2025-06-15", "color": "#9b59b6", "category": "T0 垫资"},
    {"name": "T0 - 销售方对接迁移", "start": "2025-06-01", "end": "2025-06-15", "color": "#9b59b6", "category": "T0 垫资"},
    {"name": "T0 - 对账功能迁移", "start": "2025-06-16", "end": "2025-06-30", "color": "#9b59b6", "category": "T0 垫资"},
    {"name": "T0 - 管理台功能迁移", "start": "2025-06-16", "end": "2025-06-30", "color": "#9b59b6", "category": "T0 垫资"},
]

# 创建图表
fig, ax = plt.subplots(figsize=(16, 10))

# 颜色映射
category_colors = {
    "个人支付": "#3498db",
    "T05 垫资": "#2ecc71",
    "浙商行 SDK": "#f39c12",
    "T0 垫资": "#9b59b6"
}

# 绘制甘特图
y_positions = range(len(tasks))
bars = []

for i, task in enumerate(tasks):
    start = datetime.strptime(task["start"], "%Y-%m-%d")
    end = datetime.strptime(task["end"], "%Y-%m-%d")
    duration = (end - start).days + 1
    
    bar = ax.barh(i, duration, left=start, height=0.6, color=task["color"], edgecolor='white', linewidth=1)
    bars.append(bar)
    
    # 添加任务标签
    ax.text(start + timedelta(days=duration/2), i, f'{task["name"]}', 
            va='center', ha='center', color='white', fontsize=9, fontweight='bold')

# 设置 y 轴
ax.set_yticks(y_positions)
ax.set_yticklabels([f'{t["category"]} {i+1}' for i, t in enumerate(tasks)], fontsize=8)

# 设置 x 轴日期格式
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax.xaxis.set_major_locator(mdates.MonthLocator())
plt.xticks(rotation=45)

# 添加网格
ax.grid(True, alpha=0.3, linestyle='--')

# 添加图例
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=color, label=cat) for cat, color in category_colors.items()]
ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)

# 添加标题
plt.title('📊 支付业务项目计划甘特图\nProject Timeline - Payment Business', 
          fontsize=16, fontweight='bold', pad=20)

# 调整布局
plt.tight_layout()
plt.subplots_adjust(right=0.75)

# 保存图片
output_path = '/home/admin/.openclaw/workspace/project_timeline.png'
plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
print(f'图片已保存至：{output_path}')

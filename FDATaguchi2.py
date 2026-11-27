
# Taguchi L8 study for 3 factors at 2 levels

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D

# Import Factors and Levels from CSV file

paramters = pd.read_csv('TaguchiSCS.csv')

# Create the Taguchi L8 design matrix
# 1 is low level, 2 is high level
L8 = pd.DataFrame({
    'Trial #': [1,2,3,4,5,6,7,8],
    'A': [1,1,1,1,2,2,2,2], # Current Amplitude (mA)
    'B': [1,1,2,2,1,1,2,2], # Pulse width (microseconds)
    'C': [1,1,2,2,2,2,1,1], # AxB
    'D': [1,2,1,2,1,2,1,2], # Electrode placement (mm)
    'E': [1,2,1,2,2,1,2,1], # AxD
    'F': [1,2,2,1,1,2,2,1], # BxD
    'G': [1,2,2,1,2,1,1,2] # AxBxD
})

# RESULTS
L8['Results'] = [8,6,18,14,20,16,35,28] # Add results from experiments

### INTERACTION PLOTS ###
fig1, axes = plt.subplots(1,3,figsize=(18,5))

# A vs B Interaction plot
sns.pointplot(data=L8, x='A', y='Results',hue='B', markers=['o','o'], ax = axes[0],errorbar=None)
axes[0].set_title('Interaction Plot: A vs B')
axes[0].set_xlabel('A: Current Amplitude (mA)')
axes[0].set_ylabel('ECAP amplitude (µV)')

#  A vs D Interaction plot
sns.pointplot(data=L8, x='A', y='Results', hue='D', markers=['o','o'], ax = axes[1], errorbar=None)
axes[1].set_title('Interaction Plot: A vs D')
axes[1].set_xlabel('A: Current Amplitude (mA)')
axes[1].set_ylabel('ECAP amplitude (µV)')

# B vs D Interaction plot
sns.pointplot(data=L8, x='B', y='Results', hue='D', markers=['o','o'], ax = axes[2], errorbar=None)
axes[2].set_title('Interaction Plot: B vs D')
axes[2].set_xlabel('B: Pulse Width (µs)')
axes[2].set_ylabel('ECAP amplitude (µV)')

plt.tight_layout()

### CUBE PLOT ###

fig2 = plt.figure()
ax2 = fig2.add_subplot(111, projection = '3d')

# Plotting cube edges
edges = [
    [(1,1,1),(2,1,1)], [(1,1,1),(1,2,1)],
    [(2,1,1),(2,2,1)], [(1,2,1),(2,2,1)],
    [(1,1,1),(1,1,2)], [(2,1,1),(2,1,2)],
    [(2,2,1),(2,2,2)], [(1,2,1),(1,2,2)],
    [(1,1,2),(2,1,2)], [(1,1,2),(1,2,2)],
    [(2,1,2),(2,2,2)], [(1,2,2),(2,2,2)]
]

for edge in edges:
    xs = [edge[0][0], edge[1][0]]
    ys = [edge[0][1], edge[1][1]]
    zs = [edge[0][2], edge[1][2]]
    ax2.plot(xs, ys, zs, 'k-')

# Add labels at vertices

for i in range(len(L8)):
    x = L8.loc[i, 'B']
    y = L8.loc[i, 'A']
    z = L8.loc[i, 'D']
    value = L8.loc[i, 'Results']

    ax2.text(x,y,z, str(value), color='red')

# Remove ticks ad grid lines
ax2.set_xticks([])
ax2.set_yticks([])
ax2.set_zticks([])

# set aspect ratio
ax2.set_box_aspect([1,1,1])

plt.title('Cube Plot')
plt.show()

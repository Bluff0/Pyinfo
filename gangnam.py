# ...existing code...
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
      

df = pd.DataFrame({
    'no of classes': [1, 3, 4, 7, 8],
    'no of students': [10, 20, 30, 40, 50]
})

fig, ax = plt.subplots(figsize=(8, 5))

# pick a color (try 'tab:blue', 'royalblue', '#2ca02c', or use a colormap)
ax = df.plot(
    x='no of classes',
    y='no of students',
    ax=ax,
    color='royalblue',
    marker='o',
    markersize=8,
    markeredgecolor='black',
    markeredgewidth=0.6,
    linestyle='--',
    linewidth=2,
    alpha=0.95,
    legend=False
)

ax.set_title('No. of students vs No. of classes', fontsize=14, fontweight='bold')
ax.set_xlabel('No. of classes', fontsize=12)
ax.set_ylabel('No. of students', fontsize=12)

ax.grid(True, linestyle=':', linewidth=0.8, alpha=0.7)
ax.tick_params(axis='both', which='major', labelsize=10)

# annotate the max point
imax = df['no of students'].idxmax()
xmax = df.loc[imax, 'no of classes']
ymax = df.loc[imax, 'no of students']
ax.scatter(xmax, ymax, s=90, facecolors='none', edgecolors='red', linewidths=1.2)
ax.annotate(f'max: {ymax}', xy=(xmax, ymax), xytext=(xmax+0.3, ymax-5),
            arrowprops=dict(arrowstyle='->', color='red'), fontsize=10)

plt.tight_layout()
plt.savefig('students_vs_classes.png', dpi=300)   # save a presentable image
plt.show()
# ...existing code...


import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch
import matplotlib.patches as mpatches

# Set up the figure
fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis('off')

# Background
ax.add_patch(Rectangle((0, 0), 12, 8, facecolor='lightgray', alpha=0.1))

# Title
ax.text(6, 7.5, 'Emotionsspezifische Haptische Stimulationsmuster', 
        fontsize=16, fontweight='bold', ha='center')

# Emotion definitions
emotions = {
    'Freude': {'freq': '60-80 Hz', 'pattern': 'Rhythmisch\nPulsierend', 'color': 'red', 'pos': (2, 6)},
    'Wut': {'freq': '20-40 Hz', 'pattern': 'Intensiv\nNiederfrequent', 'color': 'orange', 'pos': (5, 6)},
    'Trauer': {'freq': '10-20 Hz', 'pattern': 'Sanft\nKontinuierlich', 'color': 'blue', 'pos': (8, 6)},
    'Angst': {'freq': '150-200 Hz', 'pattern': 'Hochfrequent\nUnregelmäßig', 'color': 'purple', 'pos': (11, 6)},
    'Ekel': {'freq': '100-150 Hz', 'pattern': 'Kurz\nAbrupt', 'color': 'green', 'pos': (2, 4)},
    'Überraschung': {'freq': 'Variable Hz', 'pattern': 'Plötzlich\nIntensiv', 'color': 'yellow', 'pos': (5, 4)},
    'Verachtung': {'freq': '30-50 Hz', 'pattern': 'Schwach\nIntermittierend', 'color': 'brown', 'pos': (8, 4)}
}

# Draw emotion boxes
for emotion, props in emotions.items():
    x, y = props['pos']
    
    # Main emotion box
    box = FancyBboxPatch((x-1.25, y-0.6), 2.5, 1.2, 
                        boxstyle="round,pad=0.1", 
                        facecolor=props['color'], alpha=0.3,
                        edgecolor=props['color'], linewidth=2)
    ax.add_patch(box)
    
    # Emotion name and frequency
    ax.text(x, y+0.2, f'\\textbf{{{emotion}}}', fontsize=10, fontweight='bold', ha='center')
    ax.text(x, y-0.1, props['freq'], fontsize=8, ha='center')
    
    # Pattern description
    pattern_box = Rectangle((x-0.9, y-1.2), 1.8, 0.8, 
                           facecolor=props['color'], alpha=0.2,
                           edgecolor=props['color'], linewidth=1)
    ax.add_patch(pattern_box)
    ax.text(x, y-0.8, props['pattern'], fontsize=7, ha='center')

# Frequency scale
ax.plot([1, 11], [1.5, 1.5], 'k-', linewidth=2)
for i, freq in enumerate(['10Hz', '50Hz', '100Hz', '150Hz', '200Hz']):
    x = 1 + i * 2.5
    ax.plot([x, x], [1.5, 1.3], 'k-', linewidth=2)
    ax.text(x, 1.1, freq, fontsize=8, ha='center')

# Amplitude indicators
amplitudes = [0.8, 1.0, 0.6, 0.9, 0.7, 1.0, 0.5]
positions = [2, 5, 8, 11, 2, 5, 8]
y_positions = [2.5, 2.5, 2.5, 2.5, 1.8, 1.8, 1.8]

for amp, x, y in zip(amplitudes, positions, y_positions):
    ax.plot([x-amp/2, x+amp/2], [y, y], 'b-', linewidth=3)
    ax.plot([x, x], [y-0.1, y+0.1], 'r-', linewidth=2)

# Labels
ax.text(6, 1, 'Frequenz (Hz)', fontsize=10, ha='center')
ax.text(6, 0.5, 'Amplitude (relativ)', fontsize=10, ha='center')

# Spatial distribution
for x, emotion in [(2, 'Freude'), (5, 'Wut'), (8, 'Trauer'), (11, 'Angst')]:
    ax.text(x, 0.8, f'{emotion}: Alle Finger', fontsize=7, ha='center')

plt.tight_layout()
plt.savefig('figures/emotion_specific_patterns.png', dpi=300, bbox_inches='tight')
plt.close()

print("Emotion patterns diagram created successfully!") 
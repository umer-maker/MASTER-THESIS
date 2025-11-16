"""
Quick script to check label distribution in processed data
"""
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

print("="*70)
print("CHECKING LABEL DISTRIBUTION IN PROCESSED DATA")
print("="*70)

data_dir = Path("./processed_data")

# Load all splits
splits = {
    'train': data_dir / "train" / "data.npz",
    'val': data_dir / "val" / "data.npz",
    'test': data_dir / "test" / "data.npz"
}

all_good = True

for split_name, path in splits.items():
    if path.exists():
        data = np.load(path)
        labels = data['labels']
        unique, counts = np.unique(labels, return_counts=True)

        print(f"\n{split_name.upper()} SET:")
        print(f"  Total samples: {len(labels)}")
        print(f"  Unique classes: {unique}")
        print(f"  Class counts: {dict(zip(unique, counts))}")

        # Calculate percentages
        percentages = counts / len(labels) * 100
        for u, c, p in zip(unique, counts, percentages):
            print(f"    Class {int(u)}: {c} samples ({p:.1f}%)")

        # Check if balanced
        if len(unique) == 1:
            print(f"  ⚠️ PROBLEM: Only ONE class present!")
            all_good = False
        elif len(unique) == 2:
            ratio = max(counts) / min(counts)
            print(f"  Imbalance ratio: {ratio:.2f}:1")
            if ratio > 3:
                print(f"  ⚠️ WARNING: Significant class imbalance")
            else:
                print(f"  ✓ Classes are reasonably balanced")
    else:
        print(f"\n{split_name.upper()} SET: NOT FOUND at {path}")
        all_good = False

print("\n" + "="*70)
if all_good:
    print("✓ ALL CHECKS PASSED - Data is ready for training!")
else:
    print("⚠️ ISSUES DETECTED - Need to reprocess data")
    print("\nRun this command to fix:")
    print("  python preprocess_dataset.py")
print("="*70)

# Visualize if data exists
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, (split_name, path) in zip(axes, splits.items()):
    if path.exists():
        data = np.load(path)
        labels = data['labels']
        unique, counts = np.unique(labels, return_counts=True)

        colors = ['green', 'red'] if len(unique) == 2 else ['gray']
        ax.bar([f'Class {int(u)}' for u in unique], counts, color=colors[:len(unique)])
        ax.set_title(f'{split_name.capitalize()} Set', fontweight='bold')
        ax.set_ylabel('Count')
        ax.grid(alpha=0.3)

        # Add labels
        for i, (u, c) in enumerate(zip(unique, counts)):
            ax.text(i, c, f'{c}\n({c/len(labels)*100:.1f}%)',
                   ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('label_check.png', dpi=150, bbox_inches='tight')
print("\nVisualization saved to: label_check.png")
plt.show()

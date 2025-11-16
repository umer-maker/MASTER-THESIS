# Project Overview - Cardiac Disease Detection

## Research Information

**Title:** Research on High-Quality 3D Point Cloud Generation Based on Deep Learning
**Student:** SIDDIQUE MALIK MUHAMMAD OWAIS (2023280186)
**Institution:** Northwestern Polytechnical University
**School:** School of Software
**Supervisor:** 石亦磊
**Degree:** Master (Software Engineering)

---

## Project Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                    MULTI-MODAL CARDIAC DISEASE DETECTION            │
│                     Hybrid AI Model with Uncertainty-Aware          │
│                    Segmentation and Attention Mechanisms            │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                           INPUT DATA SOURCES                         │
├──────────────┬──────────────┬──────────────┬──────────────┬─────────┤
│   MRI Images │  CT Scans    │  X-ray Images│ Point Clouds │   EHR   │
│   (3D/4D)    │   (3D)       │    (2D)      │    (3D)      │  Data   │
└──────────────┴──────────────┴──────────────┴──────────────┴─────────┘
       ↓              ↓               ↓              ↓            ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      PREPROCESSING PIPELINE                          │
├─────────────────────────────────────────────────────────────────────┤
│  • Normalize images                                                  │
│  • Resize to 256x256                                                 │
│  • Generate 3D point clouds (2048 points)                            │
│  • Process EHR features                                              │
│  • Train/Val/Test split (70%/15%/15%)                                │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│                       HYBRID AI MODEL                                │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌───────────────────┐  ┌───────────────────┐  ┌──────────────────┐│
│  │  Imaging Encoder  │  │PointCloud Encoder │  │   EHR Encoder    ││
│  │      (CNN)        │  │    (PointNet)     │  │      (MLP)       ││
│  │                   │  │                   │  │                  ││
│  │  Input: 256x256   │  │ Input: 2048x3     │  │ Input: N features││
│  │  Output: 512-dim  │  │ Output: 256-dim   │  │ Output: 128-dim  ││
│  └───────────────────┘  └───────────────────┘  └──────────────────┘│
│            ↓                      ↓                      ↓           │
│            └──────────────────────┴──────────────────────┘           │
│                                   ↓                                  │
│              ┌────────────────────────────────────┐                  │
│              │   Feature Concatenation (896-dim)  │                  │
│              └────────────────────────────────────┘                  │
│                                   ↓                                  │
│              ┌────────────────────────────────────┐                  │
│              │  Uncertainty-Aware Segmentation    │                  │
│              │      (Mamba Framework)             │                  │
│              │  • Estimate uncertainty            │                  │
│              │  • Refine features                 │                  │
│              └────────────────────────────────────┘                  │
│                                   ↓                                  │
│              ┌────────────────────────────────────┐                  │
│              │     Attention Mechanism            │                  │
│              │  • Prioritize critical features    │                  │
│              │  • Focus on cardiac regions        │                  │
│              └────────────────────────────────────┘                  │
│                                   ↓                                  │
│              ┌────────────────────────────────────┐                  │
│              │   Fusion & Classification          │                  │
│              │   • 3-layer MLP                    │                  │
│              │   • Dropout (0.5, 0.3)             │                  │
│              │   • Output: 2 classes              │                  │
│              └────────────────────────────────────┘                  │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│                         OUTPUT & EVALUATION                          │
├─────────────────────────────────────────────────────────────────────┤
│  • Binary Classification: CVD / No CVD                               │
│  • Metrics: Accuracy, Precision, Recall, F1, AUC                     │
│  • Uncertainty scores for predictions                                │
│  • Attention weights for interpretability                            │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Pipeline

```
┌──────────────────┐
│  Raw Datasets    │
│  - ACDC (MRI)    │
│  - MM-WHS (CT)   │
│  - NIH (X-ray)   │
│  - MIMIC (EHR)   │
└────────┬─────────┘
         │
         ↓
┌──────────────────────────┐
│ download_dataset.py      │
│ • Create directories     │
│ • Download datasets      │
│ • Generate synthetic EHR │
└────────┬─────────────────┘
         │
         ↓
┌──────────────────────────┐
│ data/                    │
│ ├── mri/                 │
│ ├── ct/                  │
│ ├── xray/                │
│ ├── ehr/                 │
│ └── pointcloud/          │
└────────┬─────────────────┘
         │
         ↓
┌──────────────────────────┐
│ preprocess_dataset.py    │
│ • Normalize images       │
│ • Generate point clouds  │
│ • Process EHR data       │
│ • Split datasets         │
└────────┬─────────────────┘
         │
         ↓
┌──────────────────────────┐
│ processed_data/          │
│ ├── train/data.npz       │
│ ├── val/data.npz         │
│ ├── test/data.npz        │
│ └── metadata.json        │
└────────┬─────────────────┘
         │
         ↓
┌──────────────────────────┐
│ train_model.py           │
│ • Load preprocessed data │
│ • Build hybrid model     │
│ • Train with attention   │
│ • Save best model        │
└────────┬─────────────────┘
         │
         ↓
┌──────────────────────────┐
│ models/                  │
│ ├── best_model.pth       │
│ ├── training_history.json│
│ └── training_curves.png  │
└──────────────────────────┘
```

---

## Key Components

### 1. Multi-Modal Encoders

| Encoder Type | Input | Architecture | Output |
|--------------|-------|--------------|--------|
| **Imaging Encoder** | 256×256 image | 5-block CNN | 512-dim |
| **Point Cloud Encoder** | 2048×3 points | PointNet | 256-dim |
| **EHR Encoder** | N features | 3-layer MLP | 128-dim |

### 2. Uncertainty-Aware Segmentation (Mamba Framework)

- **Purpose:** Handle ambiguous regions in medical images
- **Components:**
  - Uncertainty estimation network
  - Feature refinement network
- **Benefits:**
  - Improved segmentation accuracy
  - Robust to noisy data
  - Focus on uncertain regions

### 3. Attention Mechanism

- **Purpose:** Prioritize critical features
- **Applied to:**
  - Cardiac anatomical structures (valves, vessels)
  - Important clinical factors (age, comorbidities)
- **Benefits:**
  - Enhanced diagnostic accuracy
  - Reduced false positives
  - Improved computational efficiency

---

## Training Configuration

```
┌─────────────────────────────────────────────────────┐
│              TRAINING HYPERPARAMETERS               │
├─────────────────────────────────────────────────────┤
│ Epochs:                    50 (with early stopping) │
│ Batch Size:                16                       │
│ Optimizer:                 Adam                     │
│ Learning Rate:             0.001 (initial)          │
│ LR Scheduler:              ReduceLROnPlateau        │
│ Loss Function:             CrossEntropyLoss         │
│ Weight Decay:              1e-5                     │
│ Early Stopping Patience:   10 epochs                │
│ Dropout Rates:             0.5, 0.3                 │
└─────────────────────────────────────────────────────┘
```

---

## Evaluation Metrics

The model is evaluated using multiple metrics:

1. **Accuracy:** Overall classification correctness
2. **Precision:** Positive predictive value
3. **Recall (Sensitivity):** True positive rate
4. **F1 Score:** Harmonic mean of precision and recall
5. **AUC-ROC:** Discrimination ability
6. **Confusion Matrix:** Detailed classification breakdown

---

## Expected Performance

Based on research objectives, the model should achieve:

- **Accuracy:** > 85%
- **Sensitivity:** > 90% (critical for early detection)
- **Specificity:** > 80%
- **AUC:** > 0.90

---

## Research Contributions

1. **Multi-Modal Integration**
   - First to combine MRI, CT, X-ray, point clouds, and EHR
   - Comprehensive patient assessment

2. **Uncertainty-Aware Segmentation**
   - Mamba framework for cardiac imaging
   - Improved accuracy in ambiguous regions

3. **Attention-Based Feature Prioritization**
   - Dynamic focus on critical cardiac structures
   - Enhanced computational efficiency

4. **Point Cloud Utilization**
   - 3D spatial information from medical images
   - Better anatomical understanding

---

## File Descriptions

### Scripts

| File | Purpose | Input | Output |
|------|---------|-------|--------|
| `download_dataset.py` | Download datasets | Dataset URLs | `data/` directory |
| `preprocess_dataset.py` | Preprocess data | `data/` | `processed_data/` |
| `train_model.py` | Train model | `processed_data/` | `models/` |
| `quick_start.py` | Run pipeline | - | All outputs |

### Data Files

| File/Directory | Contents |
|----------------|----------|
| `data/` | Raw medical datasets |
| `processed_data/` | Preprocessed train/val/test splits |
| `models/` | Trained models and history |
| `requirements.txt` | Python dependencies |
| `README.md` | Comprehensive documentation |

---

## Usage Timeline

```
Week 1-2:  Dataset Collection
           └─> Run download_dataset.py
           └─> Register for medical datasets
           └─> Manually download required data

Week 3:    Data Preprocessing
           └─> Run preprocess_dataset.py
           └─> Verify processed data quality
           └─> Check train/val/test splits

Week 4-6:  Model Training
           └─> Run train_model.py
           └─> Monitor training progress
           └─> Analyze training curves

Week 7-8:  Evaluation & Analysis
           └─> Test on test set
           └─> Compare with baselines
           └─> Write thesis results

Week 9-12: Thesis Writing
           └─> Document methodology
           └─> Present results
           └─> Prepare defense
```

---

## Hardware Requirements

### Minimum Requirements
- **CPU:** Intel i5 or AMD Ryzen 5
- **RAM:** 8 GB
- **Storage:** 50 GB free space
- **GPU:** Optional (CPU training possible)

### Recommended Requirements
- **CPU:** Intel i7/i9 or AMD Ryzen 7/9
- **RAM:** 16 GB or more
- **Storage:** 100 GB+ SSD
- **GPU:** NVIDIA GPU with 8GB+ VRAM (RTX 3060/3070 or better)

---

## Software Dependencies

### Core Libraries
- PyTorch >= 2.0.0
- NumPy >= 1.24.0
- Pandas >= 2.0.0

### Medical Imaging
- nibabel >= 5.1.0
- SimpleITK >= 2.2.1
- pydicom >= 2.3.1

### Image Processing
- OpenCV >= 4.8.0
- scikit-image

### Machine Learning
- scikit-learn >= 1.3.0
- scipy >= 1.11.0

---

## Troubleshooting Guide

### Issue 1: CUDA Out of Memory
**Solution:** Reduce batch size in train_model.py (line ~600):
```python
batch_size = 8  # Reduce from 16
```

### Issue 2: Dataset Download Requires Registration
**Solution:** Many medical datasets require manual registration:
1. Visit dataset website
2. Complete registration form
3. Request data access
4. Download manually to data/ directory

### Issue 3: Slow Training on CPU
**Solution:** Use smaller model or subset of data:
```python
# In train_model.py, modify model dimensions
imaging_dim=256,  # Reduce from 512
pointcloud_dim=128,  # Reduce from 256
```

### Issue 4: Missing Medical Imaging Libraries
**Solution:** Install separately:
```bash
pip install nibabel SimpleITK pydicom
```

---

## Future Enhancements

1. **Real-time Inference**
   - Deploy model as web service
   - Clinical integration

2. **Explainable AI**
   - Grad-CAM visualization
   - Feature importance analysis

3. **Multi-Disease Detection**
   - Extend to other cardiac conditions
   - Multi-label classification

4. **Federated Learning**
   - Privacy-preserving training
   - Multi-hospital collaboration

---

## Academic Timeline

```
Month 1-3:   Literature Review & Dataset Collection
Month 4-6:   Model Development & Implementation
Month 7-9:   Training & Evaluation
Month 10-12: Thesis Writing & Defense Preparation
```

---

## References & Resources

### Key Papers
1. Guo et al. (2023) - Cross-modality cardiac segmentation
2. Bernard et al. (2018) - Deep learning for cardiac MRI
3. ACDC Challenge paper
4. MICCAI MM-WHS Challenge paper

### Datasets
- ACDC: https://www.creatis.insa-lyon.fr/Challenge/acdc/
- MM-WHS: http://www.sdspeople.fudan.edu.cn/zhuangxiahai/0/mmwhs/
- NIH Chest X-ray: https://www.kaggle.com/nih-chest-xrays/data
- MIMIC: https://physionet.org/content/mimiciii/

### Tools & Frameworks
- PyTorch: https://pytorch.org/
- Medical Imaging in Python: https://nipy.org/
- PointNet: https://github.com/charlesq34/pointnet

---

**Project Start Date:** December 2024
**Expected Completion:** 2025

---

*For questions or issues, refer to README.md or contact your supervisor.*

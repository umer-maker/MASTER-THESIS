# Research on High-Quality 3D Point Cloud Generation Based on Deep Learning

## Multi-Modal Cardiac Disease Detection using AI

**Author:** SIDDIQUE MALIK MUHAMMAD OWAIS
**Student No.:** 2023280186
**Institution:** Northwestern Polytechnical University
**School:** School of Software
**Degree:** Master (Software Engineering)

---

## Project Overview

This project implements a hybrid AI model for **early-stage cardiovascular disease (CVD) detection** by integrating:

- **Multi-modal medical imaging** (MRI, CT, X-ray)
- **3D point clouds** generated from medical images
- **Electronic Health Records (EHR)** data

The model utilizes:
- **Uncertainty-aware segmentation** (Mamba framework)
- **Attention mechanisms** for feature prioritization
- **Multi-input neural networks** for data fusion

---

## Project Structure

```
model-training-project/
├── download_dataset.py         # Script 1: Dataset download
├── preprocess_dataset.py       # Script 2: Data preprocessing
├── train_model.py              # Script 3: Model training
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── data/                       # Raw datasets (created by download script)
│   ├── mri/                   # MRI images
│   ├── ct/                    # CT scans
│   ├── xray/                  # X-ray images
│   ├── ehr/                   # Electronic health records
│   └── pointcloud/            # Point cloud data
│
├── processed_data/            # Preprocessed data (created by preprocessing script)
│   ├── train/                 # Training split
│   ├── val/                   # Validation split
│   ├── test/                  # Test split
│   └── metadata.json          # Dataset metadata
│
└── models/                    # Trained models (created by training script)
    ├── best_model.pth         # Best model checkpoint
    ├── training_history.json  # Training metrics
    └── training_curves.png    # Training visualization
```

---

## Installation

### 1. Clone or Setup Project Directory

```bash
cd c:\Users\S\Desktop\Projects\model-training-project
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install PyTorch (GPU version recommended)

For CUDA-enabled GPU:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

For CPU only:
```bash
pip install torch torchvision torchaudio
```

---

## Usage

### Step 1: Download Datasets

Run the dataset download script:

```bash
python download_dataset.py
```

**Note:** Many medical datasets require registration and manual download due to privacy regulations. The script will:
- Create the necessary directory structure
- Provide download links and instructions
- Create synthetic EHR data for testing

**Datasets to download:**

1. **ACDC (Cardiac MRI)** - https://www.creatis.insa-lyon.fr/Challenge/acdc/
2. **MICCAI MM-WHS (CT/MRI)** - http://www.sdspeople.fudan.edu.cn/zhuangxiahai/0/mmwhs/
3. **NIH Chest X-ray** - Via Kaggle API or https://www.kaggle.com/nih-chest-xrays/data
4. **MIMIC-III/IV (EHR)** - https://physionet.org/content/mimiciii/

### Step 2: Preprocess Data

After downloading datasets, run the preprocessing script:

```bash
python preprocess_dataset.py
```

This script will:
- Load and normalize medical images (MRI, CT, X-ray)
- Generate 3D point clouds from volumetric data
- Process EHR clinical data
- Merge multi-modal data
- Split into train/validation/test sets
- Save processed data in `.npz` format

**Expected output:**
- Processed data in `./processed_data/`
- Train/val/test splits
- Metadata and scalers

### Step 3: Train the Model

Run the training script:

```bash
python train_model.py
```

**Training configuration:**
- **Epochs:** 50 (with early stopping)
- **Batch size:** 16
- **Optimizer:** Adam (lr=0.001)
- **Loss function:** CrossEntropyLoss
- **Device:** Automatic GPU/CPU detection

**Expected output:**
- Best model saved to `./models/best_model.pth`
- Training history in `./models/training_history.json`
- Training curves visualization in `./models/training_curves.png`

---

## Model Architecture

### Hybrid Cardiac Disease Detection Model

The model consists of the following components:

#### 1. **Multi-Modal Encoders**

- **Imaging Encoder (CNN):** Processes MRI/CT/X-ray images
  - 5 convolutional blocks with batch normalization
  - Output: 512-dimensional features

- **Point Cloud Encoder (PointNet):** Processes 3D point clouds
  - 3 Conv1D layers with batch normalization
  - Global max pooling
  - Output: 256-dimensional features

- **EHR Encoder (MLP):** Processes clinical data
  - 3 fully connected layers with dropout
  - Output: 128-dimensional features

#### 2. **Uncertainty-Aware Segmentation (Mamba Framework)**

- Estimates uncertainty in feature representations
- Refines features in uncertain regions
- Improves segmentation accuracy

#### 3. **Attention Mechanism**

- Prioritizes critical cardiac regions
- Focuses on important clinical features
- Enhances diagnostic efficiency

#### 4. **Fusion and Classification**

- Combines all modalities
- 3-layer MLP classifier
- Binary classification (CVD vs. No CVD)

**Total Parameters:** ~5-10 million (depending on configuration)

---

## Key Features

### 1. Multi-Modal Data Integration
- Combines imaging, point cloud, and clinical data
- Handles missing modalities gracefully
- Cross-modality feature fusion

### 2. Uncertainty-Aware Segmentation
- Identifies uncertain regions in medical images
- Refines predictions adaptively
- Improves segmentation quality

### 3. Attention Mechanisms
- Prioritizes critical cardiac structures
- Focuses on relevant clinical features
- Reduces false positives

### 4. Point Cloud Generation
- Converts 3D medical images to point clouds
- Captures spatial relationships
- Enables 3D structure analysis

---

## Dataset Information

### Medical Imaging Datasets

1. **ACDC (Automated Cardiac Diagnosis Challenge)**
   - Modality: Cardiac MRI
   - Size: 150 patients
   - Annotations: LV, RV, myocardium

2. **MICCAI MM-WHS**
   - Modality: CT and MRI
   - Size: 40 cardiac images (20 CT + 20 MRI)
   - Annotations: 7 cardiac substructures

3. **NIH Chest X-ray Dataset**
   - Modality: Chest X-rays
   - Size: 112,120 images
   - Labels: 14 disease classes including cardiomegaly

### Clinical Data

4. **MIMIC-III/IV Clinical Database**
   - Type: Electronic Health Records
   - Size: 40,000+ ICU patients
   - Data: Demographics, vitals, labs, medications, diagnoses

---

## Performance Metrics

The model is evaluated using:

- **Accuracy:** Overall classification accuracy
- **Precision:** True positive rate
- **Recall (Sensitivity):** Detection rate
- **F1 Score:** Harmonic mean of precision and recall
- **AUC-ROC:** Area under the ROC curve
- **Confusion Matrix:** Detailed classification results

---

## Research Objectives

### Main Aim
Develop a hybrid AI model for early-stage cardiac disease detection by integrating multi-modal data with uncertainty-aware segmentation and attention mechanisms.

### Specific Objectives

1. Design multi-input neural network for multi-modal data processing
2. Implement uncertainty-aware segmentation using Mamba framework
3. Integrate attention mechanisms for critical feature prioritization
4. Evaluate model performance in early-stage CVD detection
5. Compare with existing single-modality approaches

---

## Expected Results

- **Improved Diagnostic Accuracy:** By leveraging multi-modal data
- **Better Segmentation Quality:** Through uncertainty-aware refinement
- **Efficient Processing:** Via attention mechanisms
- **Real-World Applications:** Clinical decision support systems

---

## Troubleshooting

### Common Issues

**1. CUDA Out of Memory**
- Reduce batch size in `train_model.py`
- Use CPU instead: Set `device = torch.device('cpu')`

**2. Missing Medical Imaging Libraries**
```bash
pip install nibabel SimpleITK pydicom
```

**3. Dataset Not Found**
- Ensure datasets are in correct directories
- Run `download_dataset.py` first
- Check `data/README.md` for instructions

**4. Slow Training**
- Use GPU if available
- Reduce image size in preprocessing
- Decrease model complexity

---

## References

1. Guo, S., et al. (2023). "Causal knowledge fusion for 3D cross-modality cardiac image segmentation." *Information Sciences*.

2. Bernard, O., et al. (2018). "Deep learning techniques for automatic MRI cardiac multi-structures segmentation and diagnosis." *IEEE TMI*.

3. ACDC Challenge: https://www.creatis.insa-lyon.fr/Challenge/acdc/

4. MIMIC Database: https://physionet.org/content/mimiciii/

5. NIH Chest X-ray: https://www.kaggle.com/nih-chest-xrays/data

---

## Citation

If you use this code or methodology in your research, please cite:

```bibtex
@mastersthesis{owais2024cardiac,
  title={Research on High-Quality 3D Point Cloud Generation Based on Deep Learning},
  author={Siddique Malik Muhammad Owais},
  school={Northwestern Polytechnical University},
  year={2024},
  type={Master's Thesis}
}
```

---

## License

This project is for academic research purposes. Please refer to individual dataset licenses for data usage restrictions.

---

## Contact

**Student:** SIDDIQUE MALIK MUHAMMAD OWAIS
**Student ID:** 2023280186
**School:** School of Software, Northwestern Polytechnical University
**Supervisor:** 石亦磊

---

## Acknowledgments

- Northwestern Polytechnical University, School of Software
- Medical imaging dataset providers (ACDC, MICCAI, NIH, MIMIC)
- Open-source deep learning community (PyTorch, scikit-learn)

---

**Last Updated:** December 2024

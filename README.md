# Deep Learning in Cybersecurity

| Course information | Details |
| --- | --- |
| Student | Arzhan Akhayev |
| Group | CS-2427 |
| University | Astana IT University (AITU) |
| Academic year | 2026–2027 |

This repository will collect laboratory assignments, practical tasks, and project work for the Deep Learning in Cybersecurity course. Assignment directories will contain the notebooks, scripts, and documentation needed to reproduce each exercise as work is added.

## Repository structure

| Path | Purpose |
| --- | --- |
| [`Labs/`](Labs/) | Laboratory work in `Lab_01/` through `Lab_05/` |
| [`Lectures/`](Lectures/) | Lecture notes and supporting references |
| [`Practical_Tasks/`](Practical_Tasks/) | Practical exercises and accompanying files |
| [`Datasets/`](Datasets/) | Dataset documentation and instructions for obtaining approved data |
| [`Models/`](Models/) | Model documentation and configuration |
| [`Final_Project/`](Final_Project/) | Final project code, notebooks, and documentation |
| [`requirements.txt`](requirements.txt) | Initial Python dependencies |
| [`.gitignore`](.gitignore) | Rules for local environments, credentials, datasets, and model artifacts |

## Installation and usage

Use Git and Python 3.11. Clone the repository and create a virtual environment.

```bash
git clone https://github.com/vee-afk/deep-learning-in-cybersecurity.git
cd deep-learning-in-cybersecurity
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell. Install the dependencies and launch Jupyter from the repository root.

```bash
python -m pip install -r requirements.txt
jupyter notebook
```

As assignments are added, open the relevant notebook or follow the instructions in its directory. Keep raw and sensitive data local and record the source and access instructions for any dataset an assignment requires.

## Technologies

- Python for programming and Jupyter for interactive notebooks
- NumPy and pandas for numerical computing and data preparation
- Matplotlib and seaborn for visualization
- scikit-learn for preprocessing, baseline models, and evaluation
- TensorFlow, PyTorch, and torchvision for deep learning

## Assignment progress

| Coursework | Status |
| --- | --- |
| [Lab 01](Labs/Lab_01/) | Awaiting upload |
| [Lab 02](Labs/Lab_02/) | Awaiting upload |
| [Lab 03](Labs/Lab_03/) | Awaiting upload |
| [Lab 04](Labs/Lab_04/) | Awaiting upload |
| [Lab 05](Labs/Lab_05/) | Awaiting upload |
| [Practical tasks](Practical_Tasks/) | Awaiting upload |
| [Final project](Final_Project/) | Awaiting upload |

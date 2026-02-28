# Gauss Matrix Calculator

A Python-based matrix calculator that solves systems of linear equations using the **Gaussian Elimination (Gauss) method**.

This project is structured using the **MVC (Model–View–Controller)** architecture to ensure clean separation of logic, user interaction, and program control flow.

---

## ✨ Features

- Solve systems of linear equations using Gaussian elimination  
- Matrix row operations and transformation logic  
- Console-based interactive interface  
- Modular and maintainable MVC architecture  
- Object-Oriented Programming (OOP) principles  
- Error handling for inconsistent or invalid systems  

---

## 🧠 How It Works

The application:

1. Accepts a system of linear equations as an augmented matrix  
2. Applies Gaussian elimination step-by-step  
3. Reduces the matrix to row-echelon (or reduced row-echelon) form  
4. Computes and displays the solution set  

---

## 🛠️ Tech Stack

- Python 3  
- Object-Oriented Programming (OOP)  
- MVC Architectural Pattern  

---

## 📂 Project Structure
```text
gauss-matrix-calculator/
│
├── Main.py
│
├── controller/
│   └── LinearSystemController.py
│
├── model/
│   └── LinearSystemModel.py
│
└── view/
    └── LinearSystemView.py
```

### Architecture Breakdown

- **Model** → Implements Gaussian elimination and matrix operations  
- **View** → Handles input/output and user interaction  
- **Controller** → Connects Model and View, managing execution flow  

---

## 📋 Prerequisites

- Python 3.10 or higher  
- Git (optional)  

---

## 🚀 Getting Started

1. Clone the repository:
```bash
git clone https://github.com/your-username/gauss-matrix-calculator.git
```
2. Navigate into the project directory:
```bash
cd gauss-matrix-calculator
```
3. Run the application:
```bash
python Main.py
```
---

## 📐 Example System

The program can solve systems such as:

```bash
2x + y - z = 8
-3x - y + 2z = -11
-2x + y + 2z = -3
```
---

## 📝 License

MIT License — free to use for educational purposes.

---

## 👩‍💻 Developer

Developed by **Daniela Quijano** as a portfolio project.

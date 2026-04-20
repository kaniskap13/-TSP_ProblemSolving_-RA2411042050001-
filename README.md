# 🌴 Tourist Travel Planner (TSP Web App)

## 📌 Overview

The **Tourist Travel Planner** is a web-based application that helps users find the **shortest possible route** to visit multiple cities and return to the starting point.

This project implements the **Travelling Salesman Problem (TSP)** using a browser-based interface powered by Streamlit.

---

## 🚀 Live Demo

👉 Add your deployed link here:

```
https://your-app.streamlit.app
```

---

## 🎯 Features

* 🌐 Runs directly in browser (no installation required)
* 📍 Enter custom city names
* 📏 Input distance matrix
* 🚀 Compute optimal route instantly
* 📊 Displays total distance and execution time
* 🗺️ Graph visualization of route using NetworkX

---

## 🧠 Algorithm Used

* Travelling Salesman Problem (TSP)
* Brute Force Approach

✔ Visits each city exactly once
✔ Returns to starting city
✔ Minimizes total distance

---

## 🛠️ Technologies Used

* Python
* Streamlit
* NetworkX
* Matplotlib

---

## ▶️ How to Run Locally

### 1. Clone repository

```
git clone https://github.com/your-username/tsp-travel-planner.git
cd tsp-travel-planner
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the app

```
python -m streamlit run app.py
```

### 4. Open in browser

```
http://localhost:8501
```

---

## 📂 Project Structure

```
tsp-travel-planner/
│
├── app.py              # Main Streamlit app
├── requirements.txt    # Dependencies
└── README.md
```

---

## 📊 Example Output

```
Route: Chennai → Salem → Madurai → Coimbatore → Chennai  
Distance: 1200 km  
Time: 5 ms
```

---

## ⚠️ Limitations

* Brute force method is slow for large number of cities (>10)
* Requires manual distance input

---

## 🚀 Future Enhancements

* Faster algorithms (Dynamic Programming / Genetic Algorithm)
* Real-world map integration
* Auto distance calculation using APIs
* Better UI/UX improvements

---

## 👨‍💻 Author

**Kaniska**

---

## 📌 Conclusion

This project demonstrates how optimization algorithms like TSP can be applied to real-world travel planning and logistics problems through an interactive web application.

---

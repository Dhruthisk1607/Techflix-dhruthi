# Techflix-dhruthi
Bengaluru Smart Mobility Engine
A modular, high-performance routing intelligence engine designed to optimize traffic flow in urban environments. This project provides a scalable backend for dynamic rerouting based on real-time traffic congestion weights.

🚀 The Problem
Urban mobility in Bengaluru faces extreme congestion, often leading to unpredictable travel times. Traditional static mapping fails to account for rapid, real-time changes in road density.

💡 The Solution
This engine implements a weighted-graph decision model. It dynamically calculates the "cost" of a path by multiplying base travel time by current congestion levels, allowing for real-time rerouting to avoid traffic bottlenecks.

🛠 Tech Stack
Language: Python 3.11+

Routing Logic: Custom Weighted-Graph Algorithm (Modular architecture for integration with OSMnx/NetworkX)

Interface: Streamlit (Headless mode for core logic validation)

Deployment: Containerized (Docker-ready)

📁 Architecture
The project follows the Model-View-Controller (MVC) pattern for maximum extensibility:

engine.py (Model): Handles graph data structures and path optimization algorithms.

app.py (Controller/View): Manages user interaction and congestion inputs.

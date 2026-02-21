# Traveling Ethiopia AI Project

## Overview

This project solves the Traveling Ethiopia problem using classical Artificial Intelligence
search techniques. It includes uninformed search, informed search, cost-based search,
adversarial decision-making, and a ROS–Gazebo based robotic navigation design.

The project is developed as part of the **Artificial Intelligence: Principles and Techniques**
course in the **Artificial Intelligence Graduate Program**.

---

## Implemented Algorithms

### Uninformed Search

- Breadth-First Search (BFS)
- Depth-First Search (DFS)

### Cost-Based Search

- Uniform Cost Search (UCS)
- Multi-Goal Uniform Cost Search (local optimality preserved)

### Informed Search

- A\* Search with heuristic function

### Adversarial Search

- MiniMax algorithm for coffee-quality decision making

### Interactive Intelligent System

- Three-wheel robot model (URDF)
- Gazebo world representing Ethiopian states
- ROS node executing BFS-based navigation

---

## Project Structure


## ROS & Gazebo Note

ROS Noetic is only supported on Ubuntu 20.04.
The current development environment uses Ubuntu Noble / Linux Mint Xia,
where ROS Noetic packages are unavailable.

The robot model, Gazebo world, and ROS navigation node are fully implemented
and can be executed on a ROS-supported system without modification.
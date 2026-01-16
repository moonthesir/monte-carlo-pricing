# 🎲 Monte Carlo Option Pricing Engine

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Educational-orange)

## 📌 Overview
This project implements a **Monte Carlo Simulation** to price European Call Options. It models the underlying asset as a stochastic process following **Geometric Brownian Motion (GBM)**. 

By simulating thousands of random price paths (parallel market scenarios), we can determine the fair value of an option today by averaging the discounted payoffs.

## ⚡️ The Physics & Math
The asset price $S_t$ is modeled using the stochastic differential equation (SDE) used in the Black-Scholes model:

$$dS_t = \mu S_t dt + \sigma S_t dW_t$$

Where:
- $\mu$: Drift (expected return)
- $\sigma$: Volatility (standard deviation of returns)
- $W_t$: Wiener Process (Brownian Motion)

The discrete-time solution used in the simulation is:

$$S_{t+1} = S_t \cdot e^{(r - 0.5\sigma^2)\Delta t + \sigma \sqrt{\Delta t} Z}$$

## 🛠️ Tech Stack
- **Python**: Core logic
- **NumPy**: Vectorized matrix operations for high-performance simulation
- **Matplotlib**: Visualization of random walk paths

## 🚀 How to Run
1. Clone the repo:
   ```bash
   git clone [https://github.com/moonthesir/monte-carlo-pricing.git](https://github.com/moonthesir/monte-carlo-pricing.git)

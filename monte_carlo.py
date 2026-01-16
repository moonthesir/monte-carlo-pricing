import numpy as np
import matplotlib.pyplot as plt

# --- 1. SET THE PARAMETERS ---
S0 = 100      # Initial Stock Price ($)
K = 105       # Strike Price ($)
T = 1.0       # Time to Maturity (1 Year)
r = 0.05      # Risk-Free Rate (5%)
sigma = 0.2   # Volatility (20%)

num_simulations = 10000
num_steps = 252
dt = T / num_steps

# --- 2. GENERATE RANDOM PATHS ---
random_shocks = np.random.standard_normal((num_steps, num_simulations))
price_paths = np.zeros((num_steps + 1, num_simulations))
price_paths[0] = S0

for t in range(1, num_steps + 1):
    drift = (r - 0.5 * sigma**2) * dt
    diffusion = sigma * np.sqrt(dt) * random_shocks[t-1]
    price_paths[t] = price_paths[t-1] * np.exp(drift + diffusion)

# --- 3. PLOT THE RESULTS ---
plt.figure(figsize=(10, 6))
plt.plot(price_paths[:, :50])
plt.title(f'Monte Carlo: {num_simulations} Simulations')
plt.xlabel('Time Steps (Days)')
plt.ylabel('Price')
plt.axhline(K, color='r', linestyle='--', label=f'Strike (${K})')
plt.legend()
plt.show()

# --- 4. PRICE THE OPTION ---
final_prices = price_paths[-1]
payoffs = np.maximum(final_prices - K, 0)
option_price = np.exp(-r * T) * np.mean(payoffs)

print(f"Projected Option Price: ${option_price:.2f}")

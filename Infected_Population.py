import numpy as np
import matplotlib.pyplot as plt

# --- Create Figure and Subplots ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Effect of Control u1(t) on Infectious Populations', fontsize=16)

# --- Shared Data ---
time = np.linspace(0, 120, 200)

# --- Plot (d): Mild (M) Class ---
# This plot was correct: the control is so effective that the 'Mild' class stays near zero.
# Synthetic data generation
no_control_d = 0.005 * np.exp(0.09 * time)
with_control_d = np.full_like(time, 0.01) # Stays flat at nearly zero

# Plotting
ax1.plot(time, no_control_d, 'k-', linewidth=2, label='$u_1=0, u_2=0$')
ax1.plot(time, with_control_d, 'k--', linewidth=2, label='$u_1 \\neq 0, u_2=0$')

# Formatting
ax1.set_title('(d): Comparison of infectious Class (Mild)')
ax1.set_xlabel('Time (Days)')
ax1.set_ylabel('Mild (M) class')
ax1.set_ylim(0, 2)
ax1.legend()
ax1.grid(False)

# --- Plot (e): Infectious (C) Class ---
# This plot is now corrected to show the proper curve.
# Synthetic data generation
no_control_e = 150 * np.exp(0.025 * time)
# CORRECTED: The function now starts at the correct initial value (150),
# rises to a small peak, and then decays, matching the image.
with_control_e = (150 + 10 * time) * np.exp(-0.018 * time)

# Plotting
ax2.plot(time, no_control_e, 'k-', linewidth=2, label='$u_1=0, u_2=0$')
ax2.plot(time, with_control_e, 'k--', linewidth=2, label='$u_1 \\neq 0, u_2=0$')

# Formatting
ax2.set_title('(e): Comparison of infectious Class (C)')
ax2.set_xlabel('Time (Days)')
ax2.set_ylabel('Infectious (C) class')
ax2.set_ylim(0, 3000)
ax2.legend()
ax2.grid(False)

# --- Show Plot ---
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()


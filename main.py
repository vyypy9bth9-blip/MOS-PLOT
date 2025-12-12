import matplotlib.pyplot as plt
import numpy as np

# 設定繪圖風格
plt.style.use('default')

# --- Plot 1: Question 5 (能帶、電場、電位) ---
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))
plt.subplots_adjust(wspace=0.3)

# 定義區域
x_metal = np.linspace(-1.5, -1, 100)
x_oxide = np.linspace(-1, 0, 100)
x_semi = np.linspace(0, 2, 200)

# 1. 能帶圖 (Energy Band Diagram)
Ef = 0
Band_bending = 0.5  # 能帶向上彎曲

# Metal
ax1.plot(x_metal, [Ef]*len(x_metal), 'k--', label=r'$E_F$')
ax1.axvspan(-1.5, -1, color='lightgray', alpha=0.5, label='Metal')

# Oxide
slope_ox = (Band_bending) / 1.0
ax1.plot(x_oxide, 4 + slope_ox * (x_oxide + 1), 'b', linewidth=2) # Ec
ax1.plot(x_oxide, -4 + slope_ox * (x_oxide + 1), 'b', linewidth=2) # Ev
ax1.axvspan(-1, 0, color='lightblue', alpha=0.3, label=r'Oxide ($SiO_2$)')

# Semiconductor
decay = np.exp(-3 * x_semi)
bending = Band_bending * decay
Ec_bulk = 1.12 / 2 + 0.3
Ev_bulk = -1.12 / 2 + 0.3
Ei_bulk = 0.3

ax1.plot(x_semi, Ec_bulk + bending, 'k', label=r'$E_C$')
ax1.plot(x_semi, Ev_bulk + bending, 'k', label=r'$E_V$')
ax1.plot(x_semi, Ei_bulk + bending, 'k:', label=r'$E_i$')
ax1.plot(x_semi, [Ef]*len(x_semi), 'k--', alpha=0.7)
ax1.axvspan(0, 2, color='lightyellow', alpha=0.3, label='Semiconductor (p-Si)')

# 使用 raw string (r'...') 避免 SyntaxWarning
ax1.set_title(r'(a) Energy Band Diagram' + '\n' + r'(Accumulation, $\phi_{ms}>0$)', fontsize=14)
ax1.set_xlabel(r'Position ($x$)', fontsize=12)
ax1.set_ylabel(r'Energy ($E$)', fontsize=12)
ax1.set_xlim(-1.5, 1.5)
ax1.set_yticks([])
ax1.legend(loc='lower right')

# 2. 電場強度分布
E_ox_val = -1.5
E_surf = -1.5
E_semi = E_surf * np.exp(-5 * x_semi)

ax2.plot(x_metal, [0]*len(x_metal), 'k', linewidth=2)
ax2.plot(x_oxide, [E_ox_val]*len(x_oxide), 'r', linewidth=2, label=r'$\mathcal{E}_{ox}$')
ax2.plot(x_semi, E_semi, 'r', linewidth=2, label=r'$\mathcal{E}_{s}$')

ax2.axvline(-1, color='k', linestyle='--', alpha=0.5)
ax2.axvline(0, color='k', linestyle='--', alpha=0.5)
ax2.axhline(0, color='k', linewidth=1)
ax2.set_title(r'(b) Electric Field Distribution' + '\n' + r'(Direction: S $\to$ M)', fontsize=14)
ax2.set_xlabel(r'Position ($x$)', fontsize=12)
ax2.set_ylabel(r'Electric Field ($\mathcal{E}$)', fontsize=12)
ax2.set_xlim(-1.2, 1.0)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend()

# 3. 電位分布
V_surf = -0.8
V_metal = -1.5
V_semi_curve = V_surf * np.exp(-3 * x_semi)
V_ox_curve = np.linspace(V_metal, V_surf, 100)

ax3.plot(x_metal, [V_metal]*len(x_metal), 'k', linewidth=2, label='Metal Potential')
ax3.plot(x_oxide, V_ox_curve, 'g', linewidth=2, label='Oxide Potential')
ax3.plot(x_semi, V_semi_curve, 'g', linewidth=2, label='Semi Potential')

ax3.axvline(-1, color='k', linestyle='--', alpha=0.5)
ax3.axvline(0, color='k', linestyle='--', alpha=0.5)
ax3.set_title(r'(c) Potential Distribution' + '\n' + r'($\phi_{ms}>0 \Rightarrow V_{metal} < 0$)', fontsize=14)
ax3.set_xlabel(r'Position ($x$)', fontsize=12)
ax3.set_ylabel(r'Potential ($V$)', fontsize=12)
ax3.set_xlim(-1.2, 1.0)
ax3.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.show()

# --- Plot 2: Question 6 (C-V 比較) ---
plt.figure(figsize=(8, 6))

Vg = np.linspace(-3, 3, 300)
Cox = 1.0

# Parallel Plate
C_parallel = np.ones_like(Vg) * Cox

# MOS (Simulated)
# HF (高頻)
C_mos_hf = np.where(Vg < 0, Cox, 
                    np.where(Vg > 1.5, 0.4, 
                             Cox * (1 - 0.4 * (Vg/1.5)**0.5)))
# LF (低頻)
C_mos_lf = np.copy(C_mos_hf)
C_mos_lf[Vg > 1.0] = 0.4 + (Cox - 0.4) * (1 - np.exp(-(Vg[Vg>1.0]-1.0)*3))

plt.plot(Vg, C_parallel, 'k--', linewidth=2, label=r'Parallel Plate Capacitor ($C = C_{ox}$)')
plt.plot(Vg, C_mos_lf, 'b-', linewidth=2, label='MOS (Low Freq)')
plt.plot(Vg, C_mos_hf, 'r-', linewidth=2, label='MOS (High Freq)')

plt.axvline(0, color='gray', linestyle=':', alpha=0.5)
plt.text(-2, 0.5, 'Accumulation', ha='center', fontsize=10, color='blue')
plt.text(0.5, 0.3, 'Depletion', ha='center', fontsize=10, color='green')
plt.text(2.5, 0.5, 'Inversion', ha='center

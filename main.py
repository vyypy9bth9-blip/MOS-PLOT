import matplotlib.pyplot as plt
import numpy as np

# 設定繪圖風格
plt.style.use('default')
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))
plt.subplots_adjust(wspace=0.3)

# 定義區域
x_metal = np.linspace(-1.5, -1, 100)
x_oxide = np.linspace(-1, 0, 100)
x_semi = np.linspace(0, 2, 200)

# --- 1. 能帶圖 (Energy Band Diagram) ---
# 參數模擬 (示意性質)
Ef = 0  # 費米能階
Vox_slope = 0.5 # 氧化層能帶斜率 (代表電場)
Band_bending = 0.5 # 半導體表面彎曲量 (向上)

# 金屬
ax1.plot(x_metal, [Ef]*len(x_metal), 'k--', label='$E_F$')
ax1.axvspan(-1.5, -1, color='lightgray', alpha=0.5, label='Metal')

# 氧化層 (絕緣體) - 假設真空能階線性變化
Ec_ox = 4
Ev_ox = -4
slope_ox = (Band_bending) / 1.0 # 簡單模擬斜率
ax1.plot(x_oxide, Ec_ox + slope_ox * (x_oxide + 1), 'b', linewidth=2) # Oxide Ec
ax1.plot(x_oxide, Ev_ox + slope_ox * (x_oxide + 1), 'b', linewidth=2) # Oxide Ev
ax1.axvspan(-1, 0, color='lightblue', alpha=0.3, label='Oxide ($SiO_2$)')

# 半導體 (p-type)
# 表面向上彎曲 (堆積)
decay = np.exp(-3 * x_semi)
bending = Band_bending * decay
Ec_bulk = 1.12 / 2 + 0.3 # 假設值
Ev_bulk = -1.12 / 2 + 0.3
Ei_bulk = 0.3

ax1.plot(x_semi, Ec_bulk + bending, 'k', label='$E_C$')
ax1.plot(x_semi, Ev_bulk + bending, 'k', label='$E_V$')
ax1.plot(x_semi, Ei_bulk + bending, 'k:', label='$E_i$')
ax1.plot(x_semi, [Ef]*len(x_semi), 'k--', alpha=0.7) # Ef
ax1.axvspan(0, 2, color='lightyellow', alpha=0.3, label='Semiconductor (p-Si)')

ax1.set_title('(a) Energy Band Diagram\n(Accumulation, $\phi_{ms}>0$)', fontsize=14)
ax1.set_xlabel('Position ($x$)', fontsize=12)
ax1.set_ylabel('Energy ($E$)', fontsize=12)
ax1.set_xlim(-1.5, 1.5)
ax1.set_yticks([])
ax1.legend(loc='lower right')
ax1.grid(False)

# 標註 bending
ax1.annotate('Upward Bending\n(Hole Accumulation)', xy=(0.1, Ev_bulk + Band_bending), 
             xytext=(0.5, Ev_bulk - 1), arrowprops=dict(arrowstyle='->'))


# --- 2. 電場強度分布 (Electric Field Distribution) ---
# 堆積狀態：金屬帶負電，半導體表面堆積電洞(正電)
# 電場方向：由正電荷(半導體)指向負電荷(金屬) -> 指向負x方向 (E < 0)
# 但通常畫絕對強度或分量。這裡畫 E(x) 分量。
# 指向負x方向意味著 E 為負值 (若定義向右為正)。
# 這裡依照講義習慣，通常 E field 指向金屬為負 (or 正 depends on sign convention). 
# Let's assume standard: Field points from + to -. S is +, M is -. Field is <-. E is negative.

E_ox_val = -1.5 # Constant field in oxide
E_surf = -1.5 # Surface field
E_semi = E_surf * np.exp(-5 * x_semi) # Decay in semiconductor

ax2.plot(x_metal, [0]*len(x_metal), 'k', linewidth=2) # Metal E=0
ax2.plot(x_oxide, [E_ox_val]*len(x_oxide), 'r', linewidth=2, label='$\mathcal{E}_{ox}$') # Oxide E constant
ax2.plot(x_semi, E_semi, 'r', linewidth=2, label='$\mathcal{E}_{s}$') # Semiconductor decay

ax2.axvline(-1, color='k', linestyle='--', alpha=0.5)
ax2.axvline(0, color='k', linestyle='--', alpha=0.5)
ax2.axhline(0, color='k', linewidth=1)
ax2.set_title('(b) Electric Field Distribution\n(Direction: S $\to$ M)', fontsize=14)
ax2.set_xlabel('Position ($x$)', fontsize=12)
ax2.set_ylabel('Electric Field ($\mathcal{E}$)', fontsize=12)
ax2.set_xlim(-1.2, 1.0)
ax2.text(-0.5, E_ox_val - 0.2, 'Constant Field', ha='center', color='r')
ax2.grid(True, linestyle=':', alpha=0.6)

# --- 3. 電位分布 (Potential Distribution) ---
# V = - integral E dx.
# E is negative constant -> V increases linearly in oxide (slope positive).
# Or: Bands bend up => Potential bends down.
# Let's use Band diagram logic: Potential ~ -Energy.
# Energy bends UP, Potential bends DOWN.
# Metal is at lower potential relative to Semiconductor bulk? No.
# Electrons flow S -> M. M is negative. Potential at M is lower.
# So V decreases from S to M.

V_bulk = 0
V_surf = -0.8 # Surface potential (lower than bulk)
V_metal = -1.5 

# Semi potential (bends down to surface)
V_semi_curve = V_surf * np.exp(-3 * x_semi)

# Oxide potential (linear drop)
V_ox_curve = np.linspace(V_metal, V_surf, 100)

ax3.plot(x_metal, [V_metal]*len(x_metal), 'k', linewidth=2, label='Metal Potential')
ax3.plot(x_oxide, V_ox_curve, 'g', linewidth=2, label='Oxide Potential')
ax3.plot(x_semi, V_semi_curve, 'g', linewidth=2, label='Semi Potential')

ax3.axvline(-1, color='k', linestyle='--', alpha=0.5)
ax3.axvline(0, color='k', linestyle='--', alpha=0.5)
ax3.set_title('(c) Potential Distribution\n($\phi_{ms}>0 \Rightarrow V_{metal} < 0$)', fontsize=14)
ax3.set_xlabel('Position ($x$)', fontsize=12)
ax3.set_ylabel('Potential ($V$)', fontsize=12)
ax3.set_xlim(-1.2, 1.0)
ax3.legend()
ax3.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.show()

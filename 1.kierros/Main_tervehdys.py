import matplotlib.pyplot as plt


# Oikeajännite
oj_pieni_R_U = [0.6, 0.8, 1.0, 1.7, 2.0, 2.7, 3.3, 3.7, 4.2, 4.7]
oj_pieni_R_I = [0.8, 0.9, 1.3, 2.3, 2.5, 3.7, 4.5, 5.2, 5.8, 6.6]
oj_suuri_R_U = [15.1, 16.7, 18.0, 19.4, 21.1, 23.9, 25.1, 27.2, 28.6, 29.7]
oj_suuri_R_I = [1.7, 1.9, 2.14, 2.21, 2.48, 2.82, 2.90, 3.16, 3.33, 3.51]

# Oikeavirta
ov_pieni_R_U = [0.58, 0.78, 0.97, 1.65, 1.95, 2.63, 3.5, 4.08, 4.57]
ov_pieni_R_I = [0.8, 1.0, 1.3, 2.2, 2.6, 3.2, 4.5, 6.0, 6.5]
ov_suuri_R_U = [14.2, 15.6, 16.9, 18.2, 19.8, 22.5, 25.5, 26.9, 27.9]
ov_suuri_R_I = [1.8, 2.0, 2.1, 2.2, 2.5, 3.0, 3.4, 3.45, 3.5]

# Kuvaajien piirto
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Pieni R
ax1.plot(oj_pieni_R_I, oj_pieni_R_U, 'x-', label='Oikeajännite')
ax1.plot(ov_pieni_R_I, ov_pieni_R_U, 'o-', label='Oikeavirta')
ax1.set_title('Pieni R')
ax1.set_xlabel('Sähkövirta (mA)')
ax1.set_ylabel('Jännite (V)')
ax1.grid(True)
ax1.legend()

# Suuri R
ax2.plot(oj_suuri_R_I, oj_suuri_R_U, 'x-', label='Oikeajännite')
ax2.plot(ov_suuri_R_I, ov_suuri_R_U, 'o-', label='Oikeavirta')
ax2.set_title('Suuri R')
ax2.set_xlabel('Sähkövirta (mA)')
ax2.set_ylabel('Jännite (V)')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()
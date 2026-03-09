
import numpy as np
import matplotlib.pyplot as plt

n = np.arange(1, 35)

poly = n ** 3                     # Shor's algorithm vs RSA: O(n^3)
expo = 2.0 ** (n / 2)            # best known attack on LWE: ~2^(n/2)

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(n, poly, linewidth=2.5, label="Shor vs RSA — polynomial  O(n³)")
ax.plot(n, expo, linewidth=2.5, label="Best attack on LWE — exponential  O(2^(n/2))")

ax.set_xlabel("security parameter  n", fontsize=12)
ax.set_ylabel("operations to break", fontsize=12)
ax.set_ylim(0, 150_000)
ax.set_title("complexity comparaison", fontsize=13, fontweight="bold")
ax.legend(fontsize=11)
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("complexity_plot.png", dpi=150)
plt.show()
print("Saved to complexity_plot.png")

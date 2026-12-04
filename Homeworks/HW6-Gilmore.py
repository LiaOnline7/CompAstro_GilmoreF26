import matplotlib.pyplot as plt
import numpy as np

# Parameters (G = 1)
G = 1.0
M = 10.0
L = 2.0

import argparse
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
    prog = "Orbital Runge Kutta",
    description = ("Plots the ODEs for a"
                   "heavy steel rod and a spherical ball-bearing, "
                   "discarded by a passing spaceship floating in zero gravity "
                   "where the ball bearing is orbiting around the rod under "
                   "the effect of its gravitational pull."
                   "The ball bearing is orbiting around the rod’s mid-point "
                   "in a plane perpendicular to the rod."
                   ))

    parser.add_argument('-N_steps',
                        nargs = '?',
                        const = 2000,
                        default = 2000,
                        type = float,
                        help = 'Number of steps (default such that h = 0.005)')

    parser.add_argument('-time_max',
                        nargs = '?',
                        const = 10,
                        default = 10,
                        type = float,
                        help = 'maximum time ran (always starts at t = 0)'
                        )
    parser.add_argument('-M',
                        nargs='?',
                        const=10,
                        default=10,
                        type=float,
                        help='Change the rod mass'
                        )

    parser.add_argument('-L',
                        nargs='?',
                        const=2,
                        default=2,
                        type=float,
                        help='Change rod length'
                        )

    args = parser.parse_args()

    if args.time_max:
        t0, tf = 0.0, int(args.time_max)
    if args.M:
        w_slab = args.M
    if args.L:
        L = int(args.L)
    if args.N_steps:
        N = int(args.N_steps)

def f(t, u):
    x, y, vx, vy = u
    r2 = x ** 2 + y ** 2
    denom = r2 * np.sqrt(r2 + 0.25 * L ** 2)
    ax = -G * M * x / denom
    ay = -G * M * y / denom
    return np.array([vx, vy, ax, ay], dtype=float)


def rk4_step(func, t, u, h):
    k1 = func(t, u)
    k2 = func(t + 0.5 * h, u + 0.5 * h * k1)
    k3 = func(t + 0.5 * h, u + 0.5 * h * k2)
    k4 = func(t + h, u + h * k3)
    return u + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


# Time grid and initial state: [x0, y0, vx0, vy0]
t = np.linspace(t0, tf, N + 1)
h = t[1] - t[0]

u = np.zeros((N + 1, 4))
u[0] = [1.0, 0.0, 0.0, 1.0]

for n in range(N):
  u[n + 1] = rk4_step(f, t[n], u[n], h)

x_orb, y_orb, vx_orb, vy_orb = u.T

# Plot y against x
fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(x_orb, y_orb, color="b", lw=1.8, label="RK4 Orbit ($t = 0$ to $10$)")
ax.scatter([x_orb[0]], [y_orb[0]], color="r", zorder=5, label="Start $(1, 0)$")
ax.scatter([0.0], [0.0], color="g", marker="8", s=70, zorder=5, label="Rod center")

ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.set_title(r"Precessing Orbit Around a Rod (RK4, $h = 0.005$, $G=1, M=10, L=2$)")
ax.set_aspect("equal", adjustable="box")
ax.tick_params(direction="in", top=True, right=True)
ax.grid(alpha=0.25)
ax.legend(loc="best")
plt.tight_layout()
plt.show()
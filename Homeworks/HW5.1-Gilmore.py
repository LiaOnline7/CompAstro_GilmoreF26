import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.cm as cm

# --- Physics & Simulation Parameters ---
sigma_thomp = 6.652e-25  # cm^2
n_e = 10e20  # cm^-3
mfp_l = 1.5e4  # cm
w_slab = 1e5  # cm

steps = 1000
N_photons = 50

all_x = []
all_y = []
import argparse
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
    prog = "Photon Path",
    description = ("Simulates the photon path for a specified"
                   " (default 50) photons Thompson scattered by electrons through a "
                   "(default 1km thick) slab"))

    parser.add_argument('-N_phot',
                        nargs = '?',
                        const = 50,
                        default = 50,
                        type = float,
                        help = 'Number of photons you throw '
                               'through the electron slab'
                        )
    parser.add_argument('-w_slab',
                        nargs='?',
                        const=1e5,
                        default=1e5,
                        type=float,
                        help='How long/wide your electron slab is in cm'
                        )

    parser.add_argument('-n_steps',
                        nargs='?',
                        const=1000,
                        default=1000,
                        type=float,
                        help='Total number of steps each photon must take along its path,'
                             'default is 1000'
                        )

    args = parser.parse_args()

    if args.N_phot:
        N_photons = int(args.N_phot)
    if args.w_slab:
        w_slab = args.w_slab
    if args.n_steps:
        steps = int(args.n_steps)

# --- Run Monte Carlo Simulation ---
for p in range(N_photons):
    x = 0.0
    y = 0.0

    x_path = [x]
    y_path = [y]

    for i in range(steps):
        U = np.random.uniform(0, 1)
        d = -mfp_l * np.log(U)

        theta = np.random.uniform(0, 2 * np.pi)

        x += d * np.cos(theta)
        y += d * np.sin(theta)

        x_path.append(x)
        y_path.append(y)

        if x < 0.01 or x >= w_slab:
            break

    all_x.append(x_path)
    all_y.append(y_path)

# Find global min/max for proper plot scaling across all photons
flat_y = [y for path in all_y for y in path]
y_min, y_max = min(flat_y), max(flat_y)

# --- Setup Animation Plot ---
fig, ax = plt.subplots(figsize=(8, 6))

ax.axvline(0, linestyle='--', label='Slab Entrance')
ax.axvline(w_slab, label='Slab Exit')

ax.set(
    xlim=(-0.1*w_slab, w_slab + 0.1*w_slab),
    ylim=(y_min - 1000, y_max + 1000),
    xlabel='Photon X-Position (cm)',
    ylabel='Photon Y-Position (cm)',
    title='Monte Carlo Photon Diffusion Animation'
)
ax.legend()

colors = cm.rainbow(np.linspace(0, 1, N_photons))

# Create a list to store the scatter plot handles for each photon
scats = []
lines = []
for p, (xp, yp) in enumerate(zip(all_x, all_y)):
    # Initialize each photon at its starting position
    scat = ax.scatter(xp[0], yp[0], color=colors[p], s=15, alpha=0.8)
    scats.append(scat)
    line, = ax.plot(xp[0], yp[0], color=colors[p], lw=1, alpha=0.2)
    lines.append(line)

# Determine the maximum number of frames needed (based on the longest photon path)
max_frames = max(len(path) for path in all_x)

def update(frame):
    for i, (xp, yp, scat, line) in enumerate(zip(all_x, all_y, scats, lines)):
        # Clamp the frame index to the lengthcd  of this specific photon's path
        idx = min(frame, len(xp) - 1)

        # Update the scatter point's coordinate
        scat.set_offsets([[xp[idx], yp[idx]]])
        line.set_xdata(xp[:idx + 1])
        line.set_ydata(yp[:idx + 1])

    return scats + lines


ani = animation.FuncAnimation(fig=fig, func=update, frames=max_frames, interval=60, blit=True)
plt.show()
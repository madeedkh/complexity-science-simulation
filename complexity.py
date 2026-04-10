import numpy as np
import matplotlib.pyplot as plt

print("Code is running...")

# Grid size
N = 50

# States
S, I, R = 0, 1, 2

# Parameters
p_infect = 0.3
p_recover = 0.05
steps = 50

# Initialize grid
grid = np.zeros((N, N))
grid[N//2, N//2] = I

# Simulation loop
for step in range(steps):
    new_grid = grid.copy()

    for i in range(N):
        for j in range(N):
            if grid[i, j] == S:
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        ni, nj = i + di, j + dj
                        if 0 <= ni < N and 0 <= nj < N:
                            if grid[ni, nj] == I:
                                if np.random.rand() < p_infect:
                                    new_grid[i, j] = I

            elif grid[i, j] == I:
                if np.random.rand() < p_recover:
                    new_grid[i, j] = R

    grid = new_grid

print("Simulation finished")

# FORCE DISPLAY
plt.figure()
plt.imshow(grid)
plt.title("Final State of Epidemic Spread")
plt.colorbar()

print("Showing plot...")
plt.show(block=True)

input("Press Enter to exit...")

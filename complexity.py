import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Grid size
N = 50

# States
S, I, R = 0, 1, 2

# Parameters
p_infect = 0.3
recovery_time = 10

# Initialize grid
grid = np.zeros((N, N))
time_infected = np.zeros((N, N))

# Start with one infected
grid[N//2, N//2] = I

def update(frame):
    global grid, time_infected
    new_grid = grid.copy()

    for i in range(N):
        for j in range(N):
            if grid[i, j] == S:
                # check neighbors
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        ni, nj = i+di, j+dj
                        if 0 <= ni < N and 0 <= nj < N:
                            if grid[ni, nj] == I:
                                if np.random.rand() < p_infect:
                                    new_grid[i, j] = I

            elif grid[i, j] == I:
                time_infected[i, j] += 1
                if time_infected[i, j] > recovery_time:
                    new_grid[i, j] = R

    grid = new_grid
    mat.set_data(grid)
    return [mat]

fig, ax = plt.subplots()
mat = ax.matshow(grid, cmap='viridis')

ani = animation.FuncAnimation(fig, update, frames=100, interval=100)
plt.show()

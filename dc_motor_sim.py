from scipy.integrate import odeint
import matplotlib.pyplot as plt
import numpy as np
import control as ct

# Plot setup
fig = plt.figure(figsize=(12, 8), layout = "constrained")
gs = fig.add_gridspec(2, 2)

ax_step_resp = fig.add_subplot(gs[:,0])
ax_mag = fig.add_subplot(gs[0, 1])
ax_pz = fig.add_subplot(gs[1, 1])

# Constants
KM = 1
L = 1
J = 1
R = 0.1

# DC motor transfer function
G = ct.tf([KM/(L*J)], [1, R/L, (KM**2)/(L*J)])

# Plots
ct.pole_zero_map(G).plot(ax=ax_pz)
ct.bode_plot(G, ax=ax_mag, plot_phase=False)
ct.step_response(G).plot(ax=ax_step_resp)
ax_step_resp.grid(True)
ax_mag.grid(True)
ax_pz.grid(True)

ax_pz.set(xlim=(-3, 1), ylim=(-3, 3), xlabel="Real", ylabel="Imaginary")

plt.show()



#------------------------------- SMD Simulation --------------------------------------
# # Initialization
# t_start = 0
# t_stop = 60
# dt = 0.1
# t = np.arange(t_start, t_stop, dt)

# # Initial Condition
# x_init = [0, 0]

# # Model Parameters
# C = 4
# K = 2 
# M = 20
# F = 5

# def step (x, t):
#     dx1dt = x[1]
#     dx2dt = (F - C*x[1] - K*x[0])/M

#     dxdt = [dx1dt, dx2dt]
#     return dxdt

# # solve ode
# x = odeint(step, x_init, t)

# x1 = x[:, 0]
# x2 = x[:, 1]

# # Plot the Results
# plt.plot(t,x1)
# plt.plot(t,x2)
# plt.title('Simulation of Mass-Spring-Damper System')
# plt.xlabel('t')
# plt.ylabel('x(t)')
# plt.legend(["x1", "x2"])
# plt.grid()
# plt.show()



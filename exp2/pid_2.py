import control
import matplotlib.pyplot as plt
import numpy as np

s = control.TransferFunction.s
G2 = 133 / (s * (s + 25))

Kp, Ki, Kd = 15, 0, 0.6
C = control.TransferFunction([Kd, Kp, Ki], [1, 0])


sys_closed = control.feedback(C * G2, 1)
t_eval = np.linspace(0, 0.1, 1000)
t, y = control.step_response(sys_closed, T=t_eval)

plt.plot(t, y)
plt.axhline(1, color='r', linestyle='--')
plt.title('PID Control of Fourth-Order System')
plt.xlabel('Time (s)')
plt.ylabel('Response')
plt.grid()
plt.show()
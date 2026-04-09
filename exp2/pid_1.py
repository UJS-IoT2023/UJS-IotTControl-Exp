import control
import matplotlib.pyplot as plt

s = control.TransferFunction.s
G1 = 10 / ((s+1)*(s+2)*(s+3)*(s+4))

Kp, Ki, Kd = 7.56, 3.41, 4.2
C = control.TransferFunction([Kd, Kp, Ki], [1, 0])


sys_closed = control.feedback(C * G1, 1)

t, y = control.step_response(sys_closed)

plt.plot(t, y)
plt.axhline(1, color='r', linestyle='--')
plt.title('PID Control of Fourth-Order System')
plt.xlabel('Time (s)')
plt.ylabel('Response')
plt.grid()
plt.show()
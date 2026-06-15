import matplotlib.pyplot as plt
import numpy as np  
from matplotlib.animation import FuncAnimation

(fig, ax) = plt.subplots(1,1)  # (1,1)は省略して　plt.subplots() でも可 

dt=0.01
ball_v = 100
x=0
y=0
point_ball = ax.scatter([x],[y], s=100)
monkey_x_initial=100 
monkey_y_initial=100
point_monkey = ax.scatter([monkey_x_initial],[monkey_y_initial], s=100)
ball_angle_deg = 45
time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes)
plt.xlim(0, 105)
plt.ylim(0, 105)
plt.xlabel("x")
plt.ylabel("y")

def update(frame):
    time =frame*dt
    ball_angle_rad = ball_angle_deg/180 *np.pi
    rakka=0.5*9.8*time**2   
    length = time*ball_v
    ball_x = length*np.cos(ball_angle_rad)
    ball_y = length*np.sin(ball_angle_rad)-rakka
    point_ball.set_offsets([ball_x,ball_y])  # ← これが重要！
    monkey_y=monkey_y_initial-rakka
    point_monkey.set_offsets([monkey_x_initial, monkey_y])  # ← これが重要！
    time_text.set_text(f'time = {time:.2f}')
ani = FuncAnimation(
    fig,
    update,                  #関数名  
    frames=200,      # 100種類 0から99まで１ずつ変える
    interval=50     # 100ms = 0.1秒間隔
)
plt.show()

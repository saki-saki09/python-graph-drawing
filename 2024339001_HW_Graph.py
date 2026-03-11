"""
    PYTHON GRAPH CRAFTING USING MATPLOTLIB MODULE
    NAME: SAKIBUL HOQUE SAKI
    REG. NO: 2024339001
"""
"""Starting from here..."""

# Module...
import matplotlib.pyplot as plt
import numpy as np

#Values for axis...
x = np.array([5, 10, 15, 20, 25, 30, 35, 40, 45])
y1 = np.array([2.716, 1.946, 1.674, 1.598, 1.526, 1.520, 1.540, 1.549, 1.661])
y2 = np.array([2.620, 1.942, 1.672, 1.556, 1.538, 1.523, 1.516, 1.511, 1.582])

#...Setting Frame...
figure, plot = plt.subplots(1, 3, figsize=(11, 5))
figure.patch.set_facecolor("lightblue")
figure.canvas.manager.set_window_title("2024339001-HW of Python Graph Module")

#...First Plot...
plot[0].plot(x, y1, label="Part A", linestyle=":", color="black", marker ="o")
plot[0].set_title("Part A")
plot[0].set_xlabel("Distance from The Center of Gravity (m)")
plot[0].set_ylabel("Time Period (s)")
plot[0].set_facecolor("pink")
plot[0].legend().get_frame().set_facecolor("yellow")

#...Second Plot...
plot[1].plot(x, y2, label="Part B", linestyle="--", color="blue", marker="x")
plot[1].set_title("Part B")
plot[1].set_xlabel("Distance from The Center of Gravity (m)")
plot[1].set_ylabel("Time Period (s)")
plot[1].set_facecolor("lightgray")
plot[1].legend().get_frame().set_facecolor("yellow")

#...Third Plot...
plot[2].plot(x, y1, label="Part A", linestyle=":", color="black", marker ="o")
plot[2].plot(x, y2, label="Part B", linestyle="--", color="blue", marker="x")
plot[2].set_title("Combined Graph")
plot[2].set_xlabel("Distance from The Center of Gravity (m)")
plot[2].set_ylabel("Time Period (s)")
plot[2].legend().get_frame().set_facecolor("yellow")


#...Graph Title...
figure.suptitle("Distance VS Time Graph of A Complex Pendulum", fontsize=12, y=0.98).set_color("red")

#...Graph Setup...
plt.subplots_adjust(wspace=0.5)
plt.tight_layout()
screen = plt.get_current_fig_manager()
screen.window.wm_geometry("+300+100") #<-Just for positioning the window
plt.show()



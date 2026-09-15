import math
import matplotlib.pyplot as plt

# Constants
g = 9.8
omega = 7.27e-5
latitude = math.radians(37.4109)

# Golf-ball values
v0 = 80.5
theta = math.radians(90.0 - 37.4109)
dt = 2.0e-6
m = 0.04593
C = 4.0e-4


def simulate(use_coriolis):
    # Initial position
    x = 0.0
    y = 0.0
    z = 0.0

    # Initial velocity
    vx = v0 * math.cos(theta)
    vy = v0 * math.sin(theta)
    vz = 0.0

    x_data = [x]
    y_data = [y]
    z_data = [z]

    maximum_height = 0.0
    step = 0

    while True:
        speed = math.sqrt(vx*vx + vy*vy + vz*vz)

        # Gravity and air resistance
        ax = -C * speed * vx / m
        ay = -g - C * speed * vy / m
        az = -C * speed * vz / m

        # Add Coriolis acceleration
        if use_coriolis:
            omega_x = -omega * math.cos(latitude)
            omega_y = omega * math.sin(latitude)

            ax = ax - 2.0 * vz * omega_y
            ay = ay + 2.0 * vz * omega_x
            az = az + 2.0 * (vx * omega_y - vy * omega_x)

        # Update position
        x = x + vx*dt + 0.5*ax*dt*dt
        y = y + vy*dt + 0.5*ay*dt*dt
        z = z + vz*dt + 0.5*az*dt*dt

        # Update velocity
        vx = vx + ax*dt
        vy = vy + ay*dt
        vz = vz + az*dt

        if y > maximum_height:
            maximum_height = y

        # Store every 1000th point
        if step % 1000 == 0:
            x_data.append(x)
            y_data.append(y)
            z_data.append(z)

        step = step + 1

        # Stop when the ball returns to the ground
        if y < 0.0:
            break

    return x_data, y_data, z_data, maximum_height, x, z


# Run without and with Coriolis
x_no, y_no, z_no, height_no, range_no, side_no = simulate(False)
x_cor, y_cor, z_cor, height_cor, range_cor, side_cor = simulate(True)

# Display numerical results
print("WITHOUT CORIOLIS")
print("Maximum height:", height_no, "m")
print("Horizontal range:", range_no, "m")

print("\nWITH CORIOLIS")
print("Maximum height:", height_cor, "m")
print("Horizontal range:", range_cor, "m")
print("Sideways displacement:", side_cor, "m")

# Plot x versus y
plt.figure()
plt.plot(x_no, y_no, label="Without Coriolis")
plt.plot(x_cor, y_cor, "--", label="With Coriolis")
plt.xlabel("Horizontal distance, x (m)")
plt.ylabel("Height, y (m)")
plt.title("Projectile Trajectory")
plt.legend()
plt.grid()
plt.savefig("projectile_xy.pdf")

# Plot x versus z
plt.figure()
plt.plot(x_no, z_no, label="Without Coriolis")
plt.plot(x_cor, z_cor, label="With Coriolis")
plt.xlabel("Horizontal distance, x (m)")
plt.ylabel("Sideways displacement, z (m)")
plt.title("Coriolis Sideways Deflection")
plt.legend()
plt.grid()
plt.savefig("projectile_xz.pdf")

plt.show()
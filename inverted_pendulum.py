import math
import pygame

# parameters
M = 1.0
m = 0.2
l = 1.0
g = 9.81
dt = 0.005
push_force = 100.0

# Initial conditions
initial_theta = math.radians(55)  # 1 radian in degrees
x = 0.0
v = 0.0
theta = initial_theta
omega = 0.0

state = [x, v, theta, omega]

def derivatives(state, F):

    x, v, theta, omega = state

    sin_theta = math.sin(theta)
    cos_theta = math.cos(theta)

    denominator = M + m * sin_theta**2

    dx = v

    dv = (F + m * l * omega**2 * sin_theta - m * g * sin_theta * cos_theta) / denominator

    d_theta = omega

    d_omega = ((M + m) * g * sin_theta - F * cos_theta- m * l * omega**2 * sin_theta * cos_theta) / (l * denominator)

    return [dx, dv, d_theta, d_omega]

def rk4(state, F, dt):

    k1 = derivatives(state, F)

    temp = []
    for i in range(4):
        temp.append(state[i] + dt / 2 * k1[i])

    k2 = derivatives(temp, F)

    temp = []
    for i in range(4):
        temp.append(state[i] + dt / 2 * k2[i])

    k3 = derivatives(temp, F)

    temp = []
    for i in range(4):
        temp.append(state[i] + dt * k3[i])

    k4 = derivatives(temp, F)

    new_state = []

    for i in range(4):
        new_state.append(
            state[i] + dt / 6 *
            (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
        )

    return new_state
F = 0
def automatic_control(state):

    x, v, theta, omega = state

    theta = (theta + math.pi) % (2 * math.pi) - math.pi

    K1 = 1.0 if mode == 3 else 0.0
    K2 = 2.0
    K3 = 30.0
    K4 = 9.0

    F = K1*x + K2*v + K3*theta + K4*omega

    F = max(-push_force, min(push_force, F))
    print(x)

    return F

def is_balanced(state):

    x, v, theta, omega = state

    theta = (theta + math.pi) % (2 * math.pi) - math.pi

    return (
        abs(x) < 0.001 and
        abs(v) < 0.005 and
        abs(theta) < math.radians(0.1) and
        abs(omega) < 0.005
    )

pygame.init()

WIDTH = 1200
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Inverted Pendulum")

clock = pygame.time.Clock()

# Drawing 
SCALE = 200

CAR_WIDTH = 120
CAR_HEIGHT = 50

CAR_Y = 400
WHEEL_RADIUS = 15
BOB_RADIUS = 20

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
CYAN = (0, 255, 255)
running = True
accumulator = 0.0

mode = 1
finished = False
balance_time = 0.0

font = pygame.font.SysFont("Arial", 30, bold=True)

while running:

    frame_time = clock.tick(60) / 1000.0
    accumulator += frame_time

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                mode = 1

            elif event.key == pygame.K_2:
                mode = 2

            elif event.key == pygame.K_3:
                mode = 3

            if event.key in (pygame.K_1,
                             pygame.K_2,
                             pygame.K_3,
                             pygame.K_SPACE):

                state = [0.0, 0.0, initial_theta, 0.0]

                accumulator = 0.0
                balance_time = 0.0
                finished = False
                F = 0.0

    # Manual mode
        keys = pygame.key.get_pressed()

    # Manual mode
    if mode == 1:

        F = 0.0

        if keys[pygame.K_r] or keys[pygame.K_d]:
            F += push_force

        if keys[pygame.K_l] or keys[pygame.K_a]:
            F -= push_force

    # Physics simulation
    while accumulator >= dt and not finished:

        # Automatic modes
        if mode == 2 or mode == 3:
            F = automatic_control(state)

        state = rk4(state, F, dt)

        # Return to origin
        if mode == 3:

            if is_balanced(state):
                balance_time += dt
            else:
                balance_time = 0.0

            if balance_time >= 0.5:
                finished = True
                F = 0.0

        accumulator -= dt

    if finished:
        accumulator = 0.0

    x, v, theta, omega = state

    # Background
    screen.fill(CYAN)
    

    #Coordinates
    car_x = int((WIDTH / 2 + x * SCALE) % WIDTH)

    
    pendulum_x = int(car_x + l * SCALE * math.sin(theta))
    pendulum_y = int(CAR_Y - l * SCALE * math.cos(theta))

    # Ground
    
    ground_y = CAR_Y + CAR_HEIGHT + WHEEL_RADIUS

    pygame.draw.rect(
    screen, GREEN,
    (0, ground_y, WIDTH, HEIGHT - ground_y)
)

    # Car
    pygame.draw.rect(
        screen, BLUE,
        (car_x - CAR_WIDTH // 2,
         CAR_Y,
         CAR_WIDTH,
         CAR_HEIGHT)
    )

    # Left wheel
    pygame.draw.circle(
        screen, BLACK,
        (car_x - 40, CAR_Y + CAR_HEIGHT),
        WHEEL_RADIUS
    )

    # Right wheel
    pygame.draw.circle(
        screen, BLACK,
        (car_x + 40, CAR_Y + CAR_HEIGHT),
        WHEEL_RADIUS
    )

    # Pendulum rod
    pygame.draw.line(
        screen, BLACK,
        (car_x, CAR_Y),
        (pendulum_x, pendulum_y),
        6
    )

    # Pendulum bob
    pygame.draw.circle(
        screen, RED,
        (pendulum_x, pendulum_y),
        BOB_RADIUS
    )

    # Pivot point
    pygame.draw.circle(
        screen, BLACK,
        (car_x, CAR_Y),
        8
    )

    # Update display
    pygame.display.flip()

    

pygame.quit()
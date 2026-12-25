# Inverted Pendulum Simulation

A Python simulation of an inverted pendulum mounted on a horizontally moving cart. The project combines nonlinear pendulum dynamics, a manually implemented fourth-order Runge–Kutta (RK4) integrator, keyboard-controlled forces, and automatic balancing in a Pygame visualization.

## Features

- Nonlinear cart–pendulum dynamics with four state variables: cart position, cart velocity, pendulum angle, and angular velocity.
- Fourth-order Runge–Kutta (RK4) numerical integration with a fixed time step of 0.005 seconds.
- Three simulation modes: manual control, automatic balancing, and automatic balancing with a return to the starting position.
- State-feedback control with a bounded horizontal force.
- Real-time 2D visualization of the cart, wheels, pendulum rod, and pendulum bob.
- Horizontal screen wrap-around for the displayed cart position.
- Reset functionality without restarting the application.

## Requirements

- Python 3
- Pygame-compatible graphics library (providing the `pygame` module)
- A graphical desktop environment

The only non-standard Python module imported by the script is `pygame`.

## Installation

1. Open a terminal in the folder containing `inverted_pendulum.py`.
2. Install Pygame:

   ```bash
   python -m pip install pygame
   ```

   Alternatively, if you use Pygame Community Edition, install `pygame-ce` instead of `pygame`:

   ```bash
   python -m pip install pygame-ce
   ```

## Running the Simulation

Run the script from its directory:

```bash
python inverted_pendulum.py
```

On Windows, you can also use:

```powershell
py inverted_pendulum.py
```

A 1200 × 700 window titled **Inverted Pendulum** opens. The simulation starts in manual mode.

## Controls

| Key | Action |
| --- | --- |
| `1` | Select manual control and reset the simulation. |
| `2` | Select automatic balancing and reset the simulation. |
| `3` | Select automatic balancing with return to origin and reset the simulation. |
| `R` or `D` | Apply a force to the right in manual mode. |
| `L` or `A` | Apply a force to the left in manual mode. |
| `Space` | Reset the simulation while keeping the current mode. |
| Close window | Exit the application. |

Each reset restores the cart position, cart velocity, and angular velocity to zero and the pendulum angle to 55°.

## Simulation Modes

### Mode 1 — Manual Control

The user applies horizontal force using the keyboard and attempts to balance the pendulum. The applied force is 100 in either direction, or zero when neither direction is pressed or both directions are pressed.

### Mode 2 — Automatic Balancing

The simulation calculates force using feedback from the cart velocity, pendulum angle, and angular velocity. Cart position is not included in this mode, so returning to the original position is not a control objective.

### Mode 3 — Automatic Balancing and Return to Origin

This mode also includes cart position in the automatic control calculation, with the objective of balancing the pendulum and returning the cart to its initial position.

The physics simulation stops when all of the following conditions remain satisfied continuously for at least 0.5 seconds:

| State variable | Absolute-value threshold |
| --- | ---: |
| Cart position | 0.001 |
| Cart velocity | 0.005 |
| Pendulum angle (relative to upright) | 0.1° |
| Angular velocity | 0.005 |

The window remains open, and the user can reset the simulation or select another mode.

## Physics and Numerical Integration

The simulation represents the system using four state variables:

- `x`: horizontal cart position
- `v`: cart velocity
- `theta`: pendulum angle measured from the upright position
- `omega`: pendulum angular velocity

The `derivatives()` function computes the state derivatives using the nonlinear cart–pendulum equations and the applied horizontal force. The `rk4()` function calculates four derivative evaluations per time step and combines them to advance the state.

The rendering loop is capped at 60 frames per second. A time accumulator allows the physics to advance independently in fixed 0.005-second steps.

### Default Parameters

| Parameter | Variable | Value |
| --- | --- | ---: |
| Cart mass | `M` | 1.0 |
| Pendulum mass | `m` | 0.2 |
| Pendulum length | `l` | 1.0 |
| Gravitational acceleration | `g` | 9.81 |
| Integration time step | `dt` | 0.005 s |
| Force limit | `push_force` | 100.0 |
| Initial pendulum angle | `initial_theta` | 55° |

### Automatic Control

The automatic controller calculates the force using the following state-feedback rule:

```text
F = K1*x + K2*v + K3*theta + K4*omega
```

The angle is normalized to the interval from −π to π before the force is calculated.

| Gain | Mode 2 | Mode 3 |
| --- | ---: | ---: |
| K1 | 0.0 | 1.0 |
| K2 | 2.0 | 2.0 |
| K3 | 30.0 | 30.0 |
| K4 | 9.0 | 9.0 |

The resulting force is clamped to the range from −100 to 100. In automatic modes, the current cart position is also printed to the terminal during each controller update.

## Implementation Notes

- Screen wrap-around affects only the displayed horizontal cart position; the underlying physical position remains unwrapped.
- The script uses Pygame drawing primitives rather than external graphics assets.
- Manual keyboard-state polling currently occurs inside the event loop. This can make manual force updates depend on window events; if no initial event is received, the keyboard-state variable may also be uninitialized.
- The initial angle is 55°, as set by the code, regardless of the adjacent source comment.

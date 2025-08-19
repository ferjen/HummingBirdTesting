# Microbit Hummingbird Testing 🤖

This project controls a **Hummingbird robot** using the **BBC micro:bit** and MicroPython.  
It demonstrates basic sensing and actions:

- Detects objects using an ultrasonic distance sensor
- Stops and activates a scoop when an obstacle is close
- Drives backwards for a short time
- Turns ~180° to change direction
- Uses LEDs to indicate state (red = obstacle, green = forward)

---

## Hardware Used
- **BBC micro:bit** (v2 recommended)
- **Hummingbird Bit Controller** (works as a motor/servo/LED hub)
- **Ultrasonic sensor** (HC-SR04 or equivalent)
- **Hummingbird DC motors** (for driving wheels)
- **Hummingbird servo motor** (for scoop mechanism)
- **LEDs or NeoPixel** (status indicators)

---

## Wiring
- Connect ultrasonic **TRIG** → `P8`, **ECHO** → `P12`
- Connect left/right drive motors to Hummingbird Bit motor ports
- Connect scoop servo to servo port (default `P1`)
- Connect LED(s) or NeoPixel strip to `P0`
- Ensure external power supply for motors/servos

*(Adjust pins in the code to match your wiring.)*

---

## Behavior
1. **Forward Mode (green LED):**  
   Robot drives forward at normal speed.
   
2. **Obstacle Detected (< 15 cm):**  
   - Stops motors  
   - LED turns **red**  
   - Lowers scoop, then raises it again  
   - Drives **backwards for 3 seconds**  
   - Rotates ~180° in place  
   - Resumes forward driving with **green LED**  

---

## Setup & Usage
1. Flash the `main.py` file onto the micro:bit using the [Mu editor](https://codewith.mu/) or MakeCode with MicroPython.  
2. Connect the micro:bit to the **Hummingbird Bit** controller.  
3. Power on the Hummingbird robot.  
4. Place the robot in an open space and watch it react to nearby objects.

---

## Customization
- Change `THRESHOLD_CM` to adjust how close objects need to be before reacting.
- Tune `TURN_180_MS` so the robot rotates ~180° on your surface.
- Adjust `scoop_down_then_up()` angles for your servo mechanism.
- Modify LED pins if you’re not using NeoPixels.

---

## Notes
- Be sure the robot is on a flat surface for turning calibration.
- The ultrasonic sensor may give noisy readings—add averaging if needed.
- Servos and motors require stable external power (not just USB).

---

## License
This project is for **educational use** with the Hummingbird and BBC micro:bit.  
Feel free to modify and share for classroom or personal robotics projects.

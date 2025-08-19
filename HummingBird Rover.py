def on_button_pressed_a():
    hummingbird.set_rotation_servo(FourPort.ONE, 100)
    hummingbird.set_rotation_servo(FourPort.TWO, -100)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    hummingbird.set_rotation_servo(FourPort.ONE, 0)
    hummingbird.set_rotation_servo(FourPort.TWO, 0)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    hummingbird.set_rotation_servo(FourPort.TWO, 100)
    hummingbird.set_rotation_servo(FourPort.ONE, -100)
input.on_button_pressed(Button.B, on_button_pressed_b)

index = 0
hummingbird.start_hummingbird()

def on_every_interval():
    hummingbird.set_led(ThreePort.ONE, 100)
    basic.pause(500)
    hummingbird.set_led(ThreePort.ONE, 0)
loops.every_interval(1000, on_every_interval)

def on_every_interval2():
    hummingbird.set_led(ThreePort.TWO, 100)
    basic.pause(200)
    hummingbird.set_led(ThreePort.TWO, 0)
loops.every_interval(500, on_every_interval2)

def on_every_interval3():
    pass
loops.every_interval(500, on_every_interval3)

def on_every_interval4():
    pass
loops.every_interval(500, on_every_interval4)

def on_forever():
    global index
    if hummingbird.get_sensor(SensorType.DISTANCE, ThreePort.ONE) < 15:
        hummingbird.set_rotation_servo(FourPort.ONE, 0)
        hummingbird.set_rotation_servo(FourPort.TWO, 0)
        hummingbird.set_tri_led(TwoPort.TWO, 255, 0, 0)
        hummingbird.set_tri_led(TwoPort.ONE, 255, 0, 0)
        basic.pause(1000)
        hummingbird.set_position_servo(FourPort.THREE, 90)
        basic.pause(1000)
        hummingbird.set_position_servo(FourPort.THREE, 180)
        basic.pause(1000)
        hummingbird.set_position_servo(FourPort.THREE, 90)
        basic.pause(1000)
        index = 5
        while index != 0:
            hummingbird.set_rotation_servo(FourPort.TWO, -100)
            hummingbird.set_rotation_servo(FourPort.ONE, 100)
            index = 5
            basic.pause(1000)
            hummingbird.set_rotation_servo(FourPort.TWO, -100)
            hummingbird.set_rotation_servo(FourPort.ONE, 100)
            basic.pause(1000)
            index = 4
            hummingbird.set_rotation_servo(FourPort.ONE, 100)
            hummingbird.set_rotation_servo(FourPort.TWO, -100)
            basic.pause(1000)
            index = 3
            hummingbird.set_rotation_servo(FourPort.ONE, 100)
            hummingbird.set_rotation_servo(FourPort.TWO, 100)
            basic.pause(1000)
            index = 2
            hummingbird.set_rotation_servo(FourPort.TWO, 100)
            hummingbird.set_rotation_servo(FourPort.TWO, 100)
            index = 1
            basic.pause(1000)
            hummingbird.set_rotation_servo(FourPort.TWO, 100)
            hummingbird.set_rotation_servo(FourPort.TWO, 100)
            index = 0
    else:
        hummingbird.set_rotation_servo(FourPort.TWO, 100)
        hummingbird.set_rotation_servo(FourPort.ONE, -100)
        hummingbird.set_tri_led(TwoPort.TWO, 0, 255, 0)
        hummingbird.set_tri_led(TwoPort.ONE, 0, 255, 0)
basic.forever(on_forever)

def on_every_interval5():
    hummingbird.set_led(ThreePort.THREE, 100)
    basic.pause(100)
    hummingbird.set_led(ThreePort.THREE, 0)
loops.every_interval(200, on_every_interval5)

def right():
    basic.show_string("R")
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_B, 60, 0)
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_C, 60, 0)
    basic.pause(500)
    go()
def left():
    basic.show_string("L")
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_B, 60, 1)
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_C, 60, 1)
    basic.pause(500)
    go()
def stop():
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_B, 0, 0)
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_C, 0, 0)
    basic.pause(500)

def on_button_pressed_a():
    global ONOFF
    ONOFF = 1
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global ONOFF, Check
    ONOFF = 0
    stop()
    Check = 0
input.on_button_pressed(Button.B, on_button_pressed_b)

def go():
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_B, 60, 1)
    RoboticsWorkshop.dd_mmotor2(MotorChannel.MOTOR_C, 60, 0)
L = 0
R = 0
Ultrasonic = 0
ONOFF = 0
Check = 0
pins.servo_write_pin(AnalogPin.P1, 90)
Check = 0
ONOFF = 0

def on_forever():
    global Ultrasonic, R, L, Check
    if ONOFF == 1 and Check == 0:
        go()
        Ultrasonic = RoboticsWorkshop.ping(DigitalPin.P16, DigitalPin.P0, PingUnit.CENTIMETERS) * 1.5
        if Ultrasonic > 2 and Ultrasonic < 30:
            stop()
            pins.servo_write_pin(AnalogPin.P1, 10)
            basic.pause(700)
            R = RoboticsWorkshop.ping(DigitalPin.P16, DigitalPin.P0, PingUnit.CENTIMETERS) * 1.5
            basic.pause(500)
            pins.servo_write_pin(AnalogPin.P1, 170)
            basic.pause(700)
            L = RoboticsWorkshop.ping(DigitalPin.P16, DigitalPin.P0, PingUnit.CENTIMETERS) * 1.5
            basic.pause(500)
            pins.servo_write_pin(AnalogPin.P1, 90)
            basic.pause(700)
            Check = 1
            if L > R and Check == 1:
                left()
                Check = 0
            elif R > L and Check == 1:
                right()
                Check = 0
basic.forever(on_forever)

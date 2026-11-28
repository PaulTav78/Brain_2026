def straight_motor_left(distance, motor_angle, motor_speed=500):

    drive.module_motor_left.run_angle(
        motor_speed,
        motor_angle,
        then=Stop.HOLD,
        wait=False
    )

    drive_base.straight(
        distance,
        then=Stop.HOLD,
        wait=False
    )

    while not drive_base.done() or not module_motor_left.done():
        wait(10)


def straight_motor_right(distance, motor_angle, motor_speed=500):

    module_motor_right.run_angle(
        motor_speed,
        motor_angle,
        then=Stop.HOLD,
        wait=False
    )

    drive_base.straight(
        distance,
        then=Stop.HOLD,
        wait=False
    )

    while not drive_base.done() or not module_motor_right.done():
        wait(10)
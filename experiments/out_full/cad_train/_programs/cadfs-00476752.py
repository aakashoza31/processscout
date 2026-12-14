import sand3d as s3d

LENGTH = 34.92
WIDTH = 19.05
THICKNESS = 3.0
PIN_D = 1.6
PIN_H = 1.763
PIN_SPACING = 11.0
END_CENTER = -LENGTH / 2 + WIDTH / 2
STRAIGHT_LENGTH = LENGTH - WIDTH / 2 + 0.05
STRAIGHT_CENTER = WIDTH / 4 + 0.025

plate = s3d.at(s3d.box("straight_plate", STRAIGHT_LENGTH, WIDTH, THICKNESS), x=STRAIGHT_CENTER)
round_end = s3d.at(s3d.cylinder("round_end", WIDTH, THICKNESS), x=END_CENTER)
s3d.join(plate, round_end)
pins = s3d.at(s3d.cylinder("pin", PIN_D, PIN_H), on=s3d.grid(2, 1, PIN_SPACING, 0), z=THICKNESS)
s3d.join(plate, pins)
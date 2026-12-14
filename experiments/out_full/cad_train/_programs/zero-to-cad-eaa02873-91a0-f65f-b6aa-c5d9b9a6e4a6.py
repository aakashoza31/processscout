import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 6.0
PIN_RADIUS = 3.0
PIN_HEIGHT = 10.0
SEAT_RADIUS = 3.5
SEAT_DEPTH = 4.0
HOLE_DIAMETER = 2.0
FILLET_RADIUS = 1.0
NOTCH_DEPTH = 5.0
NOTCH_WIDTH = 12.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0

plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
notch = s3d.at(s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_DEPTH + THICKNESS + PIN_HEIGHT + SEAT_DEPTH, THICKNESS), x=-LENGTH / 2 + NOTCH_DEPTH / 2, y=WIDTH / 2 - NOTCH_DEPTH / 2, z=THICKNESS / 2)
s3d.cut(plate, notch)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=1.0)
s3d.pocket(plate, s3d.circle(SEAT_RADIUS * 2), depth=SEAT_DEPTH)
pin = s3d.at(s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_HEIGHT), z=THICKNESS)
s3d.join(plate, pin)
s3d.hole(plate, HOLE_DIAMETER)

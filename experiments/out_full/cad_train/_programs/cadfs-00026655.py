import sand3d as s3d
import math

BASE_RADIUS = 76.2
BASE_DEPTH = 38.1
PLATE_WIDTH = 38.1
PLATE_THICKNESS = 12.7
PLATE_HEIGHT = 38.1
CORNER_RADIUS = 12.7
PLATE_SPACING = 25.4
PIN_RADIUS = 6.35
PIN_LENGTH = 25.4

base = s3d.cylinder("base", 2 * BASE_RADIUS, BASE_DEPTH)
plate_offset = (PLATE_SPACING + PLATE_THICKNESS) / 2
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_THICKNESS), PLATE_HEIGHT)
s3d.fillet(plate, CORNER_RADIUS, edges="top")
plate_a = s3d.at(s3d.copy(plate), y=-plate_offset, z=BASE_DEPTH)
plate_b = s3d.at(plate, y=plate_offset, z=BASE_DEPTH)
pin = s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_LENGTH)
pin = s3d.at(pin, z=57.15, rx=90)
s3d.join(base, plate_a, plate_b, pin)
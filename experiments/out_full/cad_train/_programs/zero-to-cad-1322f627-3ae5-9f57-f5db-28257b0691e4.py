import sand3d as s3d
import math

MAX_DIM = 100
LEVER_LENGTH = 70
HANDLE_LENGTH = 15
BASE_WIDTH = 30
BASE_LENGTH = 20
BASE_THICKNESS = 10
HEX_FLAT = 12
PIVOT_HOLE_DIA = 6
KNURL_DEPTH = 1
KNURL_RADIUS = 2
KNURL_SPACING = 5

Y_SHIFT = -((BASE_LENGTH / 2 - LEVER_LENGTH) + (BASE_LENGTH / 2 + HANDLE_LENGTH)) / 2
base = s3d.at(s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS), y=Y_SHIFT)
s3d.hole(base, PIVOT_HOLE_DIA, on=(0, Y_SHIFT))
lever = s3d.at(s3d.extrude("Lever", s3d.polygon(6, HEX_FLAT / math.cos(math.pi / 6)), LEVER_LENGTH), y=BASE_LENGTH / 2 + Y_SHIFT, z=BASE_THICKNESS, rx=90)
grip = s3d.at(s3d.cylinder("Grip", HEX_FLAT, HANDLE_LENGTH), y=BASE_LENGTH / 2 + HANDLE_LENGTH + Y_SHIFT, z=BASE_THICKNESS, rx=90)
s3d.join(base, lever, grip)
knurl_frame = s3d.Frame((0, BASE_LENGTH / 2 + HANDLE_LENGTH + Y_SHIFT, BASE_THICKNESS), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(base, s3d.circle(KNURL_RADIUS * 2), depth=KNURL_DEPTH, on=s3d.grid(4, 4, KNURL_SPACING, KNURL_SPACING, on=knurl_frame))
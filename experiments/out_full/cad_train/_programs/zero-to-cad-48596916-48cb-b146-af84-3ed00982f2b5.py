import sand3d as s3d
import math

OVERALL_LENGTH = 80.0
ARM_WIDTH = 20.0
BASE_THICKNESS = 10.0
HEX_FLAT_TO_FLAT = 15.0
HEX_HEIGHT = 12.0
FLAT_DEPTH = 2.0
FLAT_WIDTH_RATIO = 0.6
FLAT_HEIGHT_RATIO = 0.8
CHAMFER_SIZE = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 4.0
RIB_SPACING = 12.0

arm_length = (OVERALL_LENGTH - ARM_WIDTH) / 2.0
flat_width = ARM_WIDTH * FLAT_WIDTH_RATIO
flat_height = BASE_THICKNESS * FLAT_HEIGHT_RATIO
hex_radius = HEX_FLAT_TO_FLAT / (3 ** 0.5)
top_radius = hex_radius - CHAMFER_SIZE / math.cos(math.pi / 6)
base = s3d.box("cross base", OVERALL_LENGTH, ARM_WIDTH, BASE_THICKNESS)
other_bar = s3d.box("cross bar", ARM_WIDTH, OVERALL_LENGTH, BASE_THICKNESS)
s3d.join(base, other_bar)
# Hex profile is oriented with a vertex along +X; taper reproduces the chamfered crown.
boss = s3d.extrude("hex boss", s3d.polygon(6, hex_radius * 2), HEX_HEIGHT, taper=math.degrees(math.atan(CHAMFER_SIZE / (HEX_HEIGHT - CHAMFER_SIZE))))
s3d.join(base, boss)
# Flats are shallow rectangular bites centered at the four arm ends.
s3d.pocket(base, s3d.rect(FLAT_DEPTH, flat_width), depth=flat_height, on=[s3d.Frame((OVERALL_LENGTH / 2 - FLAT_DEPTH / 2, 0, BASE_THICKNESS)).turn(rx=180), s3d.Frame((-(OVERALL_LENGTH / 2 - FLAT_DEPTH / 2), 0, BASE_THICKNESS)).turn(rx=180), s3d.Frame((0, OVERALL_LENGTH / 2 - FLAT_DEPTH / 2, BASE_THICKNESS)).turn(rx=180), s3d.Frame((0, -(OVERALL_LENGTH / 2 - FLAT_DEPTH / 2), BASE_THICKNESS)).turn(rx=180)])
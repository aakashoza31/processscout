import sand3d as s3d
import math
FLANGE_RADIUS = 14.605
FLANGE_DEPTH = 9.017
SHAFT_RADIUS = 6.35
SHAFT_LENGTH = 27.94
HEX_APOTHEM = 5.334
HEX_RADIUS = HEX_APOTHEM / math.cos(math.pi / 6)
HEX_LENGTH = 40.64
BOTTOM_RECESS_RADIUS = 8.255
BOTTOM_RECESS_DEPTH = 2.3
INNER_RECESS_RADIUS = 5.06
INNER_RECESS_DEPTH = 4.1
BOLT_CIRCLE_RADIUS = 10.05
HOLE_DIAMETER = 3.1
OVERLAP = 0.001
flange = s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_DEPTH)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=FLANGE_DEPTH)
s3d.join(flange, shaft)
hex_post = s3d.at(s3d.extrude("Hexagonal post", s3d.polygon(6, 2 * HEX_RADIUS), HEX_LENGTH), z=FLANGE_DEPTH + SHAFT_LENGTH)
s3d.join(flange, hex_post)
s3d.hole(flange, 2 * BOTTOM_RECESS_RADIUS, depth=BOTTOM_RECESS_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(flange, 2 * INNER_RECESS_RADIUS, depth=INNER_RECESS_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(4, BOLT_CIRCLE_RADIUS))
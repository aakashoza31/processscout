import sand3d as s3d
import math
OUTER_DIA = 80.0
INNER_DIA = 15.0
THICKNESS = 10.0
FILLET_RADIUS = 3.0
HOLE_DIA = 6.0
CSK_ANGLE = 82.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 0.8
KNURL_SPACING = 4.0
KEY_WIDTH = 4.0
KEY_LENGTH = 30.0
KEY_ANGLE = 45.0
flange = s3d.tube("Flange", OUTER_DIA, INNER_DIA, THICKNESS)
s3d.fillet(flange, FILLET_RADIUS, edges="all")
key_center_radius = (OUTER_DIA / 2 + INNER_DIA / 2) / 2
x_off = key_center_radius * math.cos(math.radians(KEY_ANGLE))
y_off = key_center_radius * math.sin(math.radians(KEY_ANGLE))
key_cutter = s3d.box("Keyway cutter", KEY_WIDTH, KEY_LENGTH, THICKNESS + 2 * THICKNESS)
key_cutter = s3d.at(key_cutter, x=x_off, y=y_off)
s3d.cut(flange, key_cutter)
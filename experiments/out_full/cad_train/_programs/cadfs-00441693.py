import sand3d as s3d
import math

OUTER_RADIUS = 10.0
BORE_RADIUS = 1.59
TOTAL_WIDTH = 10.0
FLANGE_THICKNESS = 1.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.0
TOOTH_COUNT = 20

body_width = TOTAL_WIDTH - 2 * FLANGE_THICKNESS
cutter_length = GROOVE_DEPTH + 0.2
cutter_center_radius = OUTER_RADIUS - GROOVE_DEPTH / 2
cutter_width = 2 * math.pi * OUTER_RADIUS / TOOTH_COUNT * 0.45
pulley = s3d.cylinder("Pulley", 2 * OUTER_RADIUS, TOTAL_WIDTH)
s3d.hole(pulley, 2 * BORE_RADIUS)
cutter = s3d.box("Flute cutter", cutter_length, cutter_width, body_width)
cutters = s3d.at(cutter, x=cutter_center_radius, z=FLANGE_THICKNESS, on=s3d.ring(TOOTH_COUNT, 0))
s3d.cut(pulley, cutters)
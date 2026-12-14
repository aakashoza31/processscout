import sand3d as s3d
import math

SHAFT_RADIUS = 7.25
FLANGE_RADIUS = 12.5
SHAFT_DEPTH = 70.0
SHAFT_OFFSET = 25.0
FLANGE_DEPTH = 5.0
FLANGE_OFFSET = 25.0
FLANGE_SHIFT_A = 20.0
FLANGE_SHIFT_B = 25.0
SHAFT_END_FILLET = 2.0
FLANGE_FILLET = 3.0
FLANGE_CHAMFER = 0.5

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_DEPTH)
shaft = s3d.at(shaft, z=0)
collar_a = s3d.tube("collar_a", 2 * FLANGE_RADIUS, 2 * SHAFT_RADIUS, FLANGE_DEPTH)
collar_a = s3d.at(collar_a, z=FLANGE_OFFSET - FLANGE_SHIFT_A + SHAFT_DEPTH / 2 - SHAFT_OFFSET)
collar_b = s3d.tube("collar_b", 2 * FLANGE_RADIUS, 2 * SHAFT_RADIUS, FLANGE_DEPTH)
collar_b = s3d.at(collar_b, z=FLANGE_OFFSET + FLANGE_SHIFT_B + SHAFT_DEPTH / 2 - SHAFT_OFFSET)
s3d.join(shaft, collar_a, collar_b)
s3d.chamfer(shaft, FLANGE_CHAMFER, angle=30)
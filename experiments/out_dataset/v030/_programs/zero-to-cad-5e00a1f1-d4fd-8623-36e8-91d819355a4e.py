import sand3d as s3d
import math

ARM_LENGTH = 70.0
ARM_WIDTH = 30.0
EXTENSION_LENGTH = 25.0
EXTENSION_WIDTH = 30.0
THICKNESS = 3.0
BEND_RADIUS = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
HOLES_PER_ROW = 4
CHAMFER = 0.5
REINFORCEMENT_THICK = 2.0
REINFORCEMENT_WIDTH = 10.0
REINFORCEMENT_OFFSET = 15.0

overall_width = ARM_WIDTH + EXTENSION_WIDTH
# The source outline occupies x=0..60 and y=0..70; centre its bounding box.
outline = s3d.poly([
    (1, 0), (59, 0),
    s3d.arc(center=(59, 1), r=1, start=-90, end=0),
    (60, 24),
    s3d.arc(center=(59, 24), r=1, start=0, end=90),
    (31, 25),
    s3d.arc(center=(31, 26), r=1, start=-90, end=-180),
    (30, 69),
    s3d.arc(center=(29, 69), r=1, start=0, end=90),
    (1, 70),
    s3d.arc(center=(1, 69), r=1, start=90, end=180),
    (0, 1),
    s3d.arc(center=(1, 1), r=1, start=180, end=270),
])
strap = s3d.extrude("strap", outline, THICKNESS)
# Source hole centres form the row x positions 0,12,24,36 and y=29,41; only interior centres survive.
s3d.hole(strap, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(x=18, y=29))
s3d.hole(strap, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(x=18, y=41))
s3d.chamfer(strap, CHAMFER, angle=20)
strap = s3d.at(strap, x=-overall_width / 2, y=-ARM_LENGTH / 2)
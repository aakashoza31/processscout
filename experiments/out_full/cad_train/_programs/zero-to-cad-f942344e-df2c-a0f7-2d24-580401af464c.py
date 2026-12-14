import sand3d as s3d
import math

LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 10.0
GROOVE_DEPTH = 6.0
GROOVE_ANGLE = 60.0
CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3

GROOVE_WIDTH = 2 * GROOVE_DEPTH * math.tan(math.radians(GROOVE_ANGLE / 2))

rail = s3d.extrude("WallMountRail", s3d.poly([
    (-WIDTH / 2, -THICKNESS / 2),
    (WIDTH / 2, -THICKNESS / 2),
    (WIDTH / 2, THICKNESS / 2),
    (GROOVE_WIDTH / 2, THICKNESS / 2),
    (0, THICKNESS / 2 - GROOVE_DEPTH),
    (-GROOVE_WIDTH / 2, THICKNESS / 2),
    (-WIDTH / 2, THICKNESS / 2),
], chamfer=CHAMFER), LENGTH)
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=LENGTH / 2).turn(rx=90).move(y=-THICKNESS / 2))
import sand3d as s3d
import math

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 30.0
CLAMP_THICKNESS = 10.0
GROOVE_ANGLE = 60.0
GROOVE_DEPTH = 6.0
HOLE_SPACING = 50.0
HOLE_OFFSET = 20.0
TAP_DIAMETER = 4.0
TAP_DEPTH = 8.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 0.5

half_groove_width = math.tan(math.radians(GROOVE_ANGLE / 2)) * GROOVE_DEPTH
clamp = s3d.extrude("Clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_DIST), CLAMP_THICKNESS)
s3d.fillet(clamp, FILLET_RADIUS, edges="top bottom")
groove = s3d.extrude("V groove tool", s3d.poly([(-half_groove_width, 0), (0, -GROOVE_DEPTH), (half_groove_width, 0)]), CLAMP_THICKNESS + 2)
groove = s3d.at(groove, z=-1)
s3d.cut(clamp, groove)
hole_x1 = -CLAMP_LENGTH / 2 + HOLE_OFFSET
holes = s3d.ring(2, HOLE_SPACING / 2).move(x=hole_x1 + HOLE_SPACING / 2)
s3d.hole(clamp, TAP_DIAMETER, depth=TAP_DEPTH, on=holes.move(z=CLAMP_THICKNESS))
import sand3d as s3d
import math

OUTER_DIA = 80.0
INNER_DIA = 20.0
THICKNESS = 10.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 5.0
V_GROOVE_DEPTH = 2.0
V_GROOVE_ANGLE = 45.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 5.0
BLIND_HOLE_RADIUS = 30.0
CHAMFER_SIZE = 0.5

half_width = V_GROOVE_DEPTH * math.tan(math.radians(V_GROOVE_ANGLE) / 2)
slot_center = OUTER_DIA / 2 - SLOT_LENGTH / 2
base = s3d.extrude("base", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(base, INNER_DIA)
groove = s3d.extrude("V groove cutter", s3d.poly([(OUTER_DIA / 2, -half_width), (OUTER_DIA / 2 - V_GROOVE_DEPTH, 0), (OUTER_DIA / 2, half_width)]), THICKNESS + 4, on=s3d.Frame((0, 0, -2)))
s3d.cut(base, groove)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 4), x=slot_center, z=-2)
s3d.cut(base, slot)
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.ring(4, BLIND_HOLE_RADIUS, on=base.face("bottom")))
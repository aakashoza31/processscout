import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_OUTER_SIDE = 50.0
FRAME_WALL_THICKNESS = 3.0
SCREW_DIAMETER = 3.0
SCREW_HEAD_DIAMETER = 6.0
SCREW_DEPTH = 4.0
EDGE_FILLET = 1.5
BOTTOM_FILLET = 0.8
SIDE_FILLET = 1.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, EDGE_FILLET, edges="all")
outer = s3d.extrude("outer frame", s3d.polygon(3, 2 * FRAME_OUTER_SIDE / math.sqrt(3.0)), FRAME_HEIGHT)
outer = s3d.at(outer, rz=90, z=BASE_THICKNESS)
s3d.join(base, outer)
inner_side = FRAME_OUTER_SIDE - 2 * FRAME_WALL_THICKNESS
inner = s3d.extrude("frame opening", s3d.polygon(3, 2 * inner_side / math.sqrt(3.0)), FRAME_HEIGHT + EDGE_FILLET)
inner = s3d.at(inner, rz=90, z=BASE_THICKNESS)
s3d.cut(base, inner)
s3d.hole(base, SCREW_DIAMETER, depth=BASE_THICKNESS, csk=(SCREW_HEAD_DIAMETER, 82.0), on=s3d.grid(2, 3, 60.0, 20.0, on=base.face("bottom")))
import sand3d as s3d
import math

OUTER_RADIUS = 40.0
THICKNESS = 5.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
CENTRAL_HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 45.0
EDGE_CHAMFER = 0.4
RIB_WIDTH = 4.0
RIB_HEIGHT = 1.0
RIB_COUNT = 4

base = s3d.cylinder("Base", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
groove_outer = s3d.cylinder("Groove", OUTER_RADIUS * 2, GROOVE_DEPTH)
groove_inner = s3d.cylinder("GrooveCore", (OUTER_RADIUS - GROOVE_WIDTH) * 2, GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=THICKNESS - GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.chamfer(base, EDGE_CHAMFER, angle=1.0)

def rib(r):
    ob = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS)
    return s3d.at(ob, x=OUTER_RADIUS - RIB_WIDTH / 2, z=0, rz=r)

ribs = s3d.at(rib(0), on=s3d.ring(RIB_COUNT, 0))
s3d.join(base, ribs)
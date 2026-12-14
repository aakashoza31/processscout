import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 8.0
LIP_OFFSET = 5.0
LIP_HEIGHT = 4.0
BORE_RADIUS = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
HOLE_CLEARANCE_DIA = 4.5
COUNTERSINK_DEPTH = 3.0
HOLE_PATTERN_RADIUS = 25.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
outer = s3d.extrude("lip outer", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), LIP_HEIGHT)
outer = s3d.at(outer, z=BASE_THICKNESS)
inner = s3d.extrude("lip opening", s3d.rect(BASE_WIDTH - 2 * LIP_OFFSET, BASE_LENGTH - 2 * LIP_OFFSET), LIP_HEIGHT)
inner = s3d.at(inner, z=BASE_THICKNESS)
s3d.cut(outer, inner)
s3d.join(base, outer)
rib = s3d.extrude("underside rib", s3d.rect(RIB_WIDTH, BASE_LENGTH - 2 * LIP_OFFSET), RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, 2 * BORE_RADIUS)
holes = s3d.ring(3, HOLE_PATTERN_RADIUS, start=0, angle=360)
s3d.hole(base, HOLE_CLEARANCE_DIA, on=holes, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
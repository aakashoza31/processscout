import sand3d as s3d
import math

CYL_RADIUS = 20
CYL_HEIGHT = 30
BASE_SIZE = 60
BASE_THICKNESS = 6
HOLE_OFFSET = 20
COUNTERSINK_DIA = 8
COUNTERSINK_DEPTH = 3
COUNTERSINK_ANGLE = 82
FILLET_RADIUS = 2
CHAMFER_DEPTH = 1
RIB_WIDTH = 6
RIB_HEIGHT = 4

base = s3d.box("base", BASE_SIZE, BASE_SIZE, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DEPTH, edges="all")
cylinder = s3d.at(s3d.cylinder("cylinder", 2 * CYL_RADIUS, CYL_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, cylinder)
rib_z = BASE_THICKNESS + CYL_HEIGHT
rib_x = s3d.at(s3d.box("rib_x", RIB_WIDTH, BASE_SIZE, RIB_HEIGHT), z=rib_z)
s3d.join(base, rib_x)
rib_y = s3d.at(s3d.box("rib_y", BASE_SIZE, RIB_WIDTH, RIB_HEIGHT), z=rib_z)
s3d.join(base, rib_y)
s3d.hole(base, COUNTERSINK_DIA, depth=BASE_THICKNESS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET), csk=(COUNTERSINK_DIA + 2 * COUNTERSINK_DEPTH * math.tan(math.radians(COUNTERSINK_ANGLE / 2)), COUNTERSINK_ANGLE))
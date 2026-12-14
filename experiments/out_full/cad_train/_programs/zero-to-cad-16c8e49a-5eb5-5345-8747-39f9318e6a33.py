import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 6.0
FLANGE_WIDTH = 40.0
FLANGE_THICKNESS = 4.0
FLANGE_HEIGHT = 15.0
HOLE_DIAMETER = 12.0
HOLE_SPACING = 30.0
COUNTERSINK_DIA = 18.0
COUNTERSINK_ANGLE = 90.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 0.8

upper_width = FLANGE_WIDTH - 2 * FLANGE_THICKNESS
upper_depth = BASE_WIDTH - 2 * FLANGE_THICKNESS
rib_length = BASE_WIDTH - 2 * BASE_THICKNESS
rib_count = int(BASE_LENGTH // RIB_SPACING) + 1
countersink_depth = (COUNTERSINK_DIA / 2 - HOLE_DIAMETER / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
lower = s3d.at(s3d.box("Flange lower", FLANGE_WIDTH, BASE_WIDTH, FLANGE_THICKNESS), z=BASE_THICKNESS)
upper = s3d.extrude("Flange upper", s3d.rect(upper_width, upper_depth), FLANGE_HEIGHT, taper=math.degrees(math.atan(CHAMFER_SIZE / FLANGE_HEIGHT)), on=base.face("top").offset(FLANGE_THICKNESS))
part = s3d.join(base, lower, upper)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(y=0, z=-RIB_HEIGHT))
part = s3d.join(part, ribs)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING), cbore=None, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
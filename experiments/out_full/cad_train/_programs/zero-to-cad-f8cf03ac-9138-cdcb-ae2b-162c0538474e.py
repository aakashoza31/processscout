import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 90.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 25.0
HOLE_ROWS = 2
HOLE_COLS = 3
CHAMFER_ANGLE = 20.0

chamfer_distance = PLATE_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE))
csk_height = (CSK_DIAMETER / 2) / math.tan(math.radians(CSK_ANGLE / 2))
base = s3d.box("BasePlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.chamfer(rib, chamfer_distance, edges="bottom")
s3d.join(base, rib)
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y)
s3d.hole(base, HOLE_DIAMETER, on=holes)
# The source countersinks lie entirely below the plate and do not intersect it.
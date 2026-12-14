import sand3d as s3d
import math
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
HEX_FLAT = 30.0
RIB_WIDTH = 20.0
RIB_OFFSET = 5.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.8
base = s3d.box("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
hexagon = s3d.polygon(6, HEX_FLAT / math.cos(math.radians(30)))
s3d.cut(base, s3d.extrude("hex_cut", hexagon, PLATE_THICKNESS + RIB_HEIGHT + 1.0, both=True))
rib_length = PLATE_WIDTH - 2 * RIB_OFFSET
rib_center_x = PLATE_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_center_x, z=PLATE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=[(-PLATE_LENGTH / 2 + 15, 0), (PLATE_LENGTH / 2 - 15, 0)], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
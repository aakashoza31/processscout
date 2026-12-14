import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 0.8
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 4.0
GROOVE_NOTCH_DEPTH = 2.5
GROOVE_ANGLE = 45.0
DIAGONAL_LENGTH = OUTER_DIAMETER * math.sqrt(2)
NUM_RIBS = int((OUTER_DIAMETER - INNER_DIAMETER) / RIB_SPACING)
CUTTER_END_EXTENSION = OUTER_DIAMETER

plate = s3d.cylinder("Washer", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER, depth=PLATE_THICKNESS)
rib_cutter = s3d.extrude("Rib pocket cutter", s3d.rect(RIB_WIDTH, PLATE_THICKNESS), RIB_HEIGHT)
rib_cutter = s3d.at(rib_cutter, y=-15, z=PLATE_THICKNESS - RIB_HEIGHT)
rib_second = s3d.copy(rib_cutter)
rib_second = s3d.at(rib_second, y=20)
s3d.cut(plate, rib_cutter, rib_second)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
groove_profile = s3d.poly([(-GROOVE_WIDTH / 2, -GROOVE_DEPTH / 2), (GROOVE_WIDTH / 2, -GROOVE_DEPTH / 2), (GROOVE_WIDTH / 2, GROOVE_DEPTH / 2), (-GROOVE_WIDTH / 2, GROOVE_DEPTH / 2), (-GROOVE_WIDTH / 2, 0), (-GROOVE_WIDTH / 2 + GROOVE_NOTCH_DEPTH, 0)])
groove = s3d.extrude("Diagonal groove cutter", groove_profile, DIAGONAL_LENGTH + 2 * CUTTER_END_EXTENSION)
groove = s3d.at(groove, x=0, y=0, z=PLATE_THICKNESS / 2, rx=90, rz=GROOVE_ANGLE)
s3d.cut(plate, groove)
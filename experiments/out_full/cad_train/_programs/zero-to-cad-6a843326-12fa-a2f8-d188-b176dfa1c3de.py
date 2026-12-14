import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 40.0
POCKET_MARGIN = 8.0
POCKET_DEPTH = 3.0
SEAL_DIAMETER = 30.0
SEAL_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_OFFSET = 10.0
FILLET_RADIUS = 0.5

pocket_width = PLATE_WIDTH - 2 * POCKET_MARGIN
pocket_length = PLATE_LENGTH - 2 * POCKET_MARGIN
cutter_extra = PLATE_THICKNESS
pocket_cutter_depth = POCKET_DEPTH + cutter_extra
pocket_bottom = PLATE_THICKNESS - POCKET_DEPTH + cutter_extra / 2 - pocket_cutter_depth / 2
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
pocket_tool = s3d.at(s3d.box("Pocket cutter", pocket_length, pocket_width, pocket_cutter_depth), z=pocket_bottom)
s3d.cut(plate, pocket_tool)
long_rib = s3d.at(s3d.box("Long rib", RIB_WIDTH, PLATE_LENGTH - 2 * RIB_OFFSET, RIB_THICKNESS), z=PLATE_THICKNESS - RIB_THICKNESS)
cross_rib = s3d.at(s3d.box("Cross rib", PLATE_WIDTH - 2 * RIB_OFFSET, RIB_WIDTH, RIB_THICKNESS), z=PLATE_THICKNESS - RIB_THICKNESS)
s3d.join(plate, long_rib, cross_rib)
s3d.chamfer(plate, FILLET_RADIUS, edges="all", angle=30)
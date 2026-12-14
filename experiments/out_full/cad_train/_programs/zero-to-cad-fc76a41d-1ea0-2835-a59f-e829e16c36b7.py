import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 6.0
CENTRAL_RIB_WIDTH = 10.0
MOUNT_OFFSET = 12.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
EDGE_CHAMFER = 0.5

base = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS + RIB_HEIGHT)
pocket_length = PLATE_LENGTH - 2 * RIB_OFFSET
pocket_width = PLATE_WIDTH - 2 * RIB_OFFSET
pocket_depth = RIB_HEIGHT + EDGE_CHAMFER
left_bay = s3d.at(s3d.extrude("left pocket", s3d.rect((pocket_length - CENTRAL_RIB_WIDTH) / 2, pocket_width, chamfer=EDGE_CHAMFER), pocket_depth), x=-(pocket_length + CENTRAL_RIB_WIDTH) / 4, z=PLATE_THICKNESS)
right_bay = s3d.at(s3d.extrude("right pocket", s3d.rect((pocket_length - CENTRAL_RIB_WIDTH) / 2, pocket_width, chamfer=EDGE_CHAMFER), pocket_depth), x=(pocket_length + CENTRAL_RIB_WIDTH) / 4, z=PLATE_THICKNESS)
s3d.cut(base, left_bay, right_bay)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))
import sand3d as s3d

PLATE_DIAMETER = 100.0
PLATE_THICKNESS = 8.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 4.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 6.0
RIB_COUNT = 12
RIB_BASE_RADIUS = PLATE_DIAMETER / 2 - RIB_LENGTH - 5.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 35.0
MOUNT_HOLE_COUNT = 4
CABLE_POCKET_WIDTH = 20.0
CABLE_POCKET_DEPTH = 6.0
CABLE_POCKET_LENGTH = 40.0
CABLE_POCKET_HEIGHT = 2.0

plate = s3d.at(s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS), z=2)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=2)
s3d.join(plate, pad)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_BASE_RADIUS))
s3d.join(plate, ribs)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET))
pocket_outer = s3d.at(s3d.box("pocket_outer", CABLE_POCKET_WIDTH, CABLE_POCKET_LENGTH, CABLE_POCKET_HEIGHT), y=-PLATE_DIAMETER / 4, z=0)
pocket_inner = s3d.at(s3d.box("pocket_inner", CABLE_POCKET_WIDTH - 2, CABLE_POCKET_LENGTH - 2, CABLE_POCKET_DEPTH + CABLE_POCKET_HEIGHT), y=-PLATE_DIAMETER / 4, z=-4)
s3d.cut(pocket_outer, pocket_inner)
s3d.join(plate, pocket_outer)
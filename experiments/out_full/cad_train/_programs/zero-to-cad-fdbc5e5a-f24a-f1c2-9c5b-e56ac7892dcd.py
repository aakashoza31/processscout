import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
CENTER_HOLE_DIAMETER = 10.0
CENTER_HOLE_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
MID_RIB_WIDTH = 4.0
MID_RIB_HEIGHT = 5.0
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS = 1.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_DIAMETER, depth=CENTER_HOLE_DEPTH, on=plate.face("top"))
outer_rib = s3d.at(s3d.box("peripheral rib", PLATE_LENGTH, PLATE_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
inner = s3d.at(s3d.box("rib cavity", PLATE_LENGTH - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.cut(outer_rib, inner)
s3d.join(plate, outer_rib)
mounts = s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts)
mid_rib = s3d.at(s3d.box("central rib", MID_RIB_WIDTH, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, MID_RIB_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, mid_rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
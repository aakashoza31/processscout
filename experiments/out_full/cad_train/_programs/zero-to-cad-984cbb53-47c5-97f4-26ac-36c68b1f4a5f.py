import sand3d as s3d
PLATE_LENGTH = 60.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 6.0
EDGE_MARGIN = 4.0
HOLE_DIAMETER = 14.0
MOUNT_DIAMETER = 5.0
MOUNT_OFFSET = 6.0
CHAMFER_DISTANCE = 3.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS), z=RIB_HEIGHT)
rib_length = PLATE_LENGTH - 2 * EDGE_MARGIN
num_ribs = int((PLATE_WIDTH - 2 * EDGE_MARGIN) / RIB_SPACING)
rib_frames = s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-RIB_SPACING / 3)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=rib_frames, z=0)
s3d.join(plate, ribs)
mounts = s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET)
s3d.hole(plate, MOUNT_DIAMETER, on=mounts)
s3d.hole(plate, HOLE_DIAMETER, on=(0, 0))
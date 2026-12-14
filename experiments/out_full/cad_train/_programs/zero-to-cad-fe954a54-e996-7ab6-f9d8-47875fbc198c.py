import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
PILOT_HOLE_DIA = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
CHAMFER_DIST = 0.8

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(base, PILOT_HOLE_DIA)

ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BASE_LENGTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING), z=BASE_THICKNESS)
s3d.join(base, ribs)

# The slot and cross-drilled mounting holes enter from the negative-Y face.
side_y = -BASE_WIDTH / 2
cut_depth = 2 * BASE_THICKNESS
slot = s3d.box("Slot tool", SLOT_WIDTH, cut_depth, BASE_THICKNESS)
slot = s3d.at(slot, x=BASE_LENGTH / 2 - SLOT_LENGTH / 2 - MOUNT_HOLE_OFFSET, y=side_y + cut_depth / 2, z=BASE_THICKNESS / 2)
s3d.cut(base, slot)

mount = s3d.cylinder("Mount tool", MOUNT_HOLE_DIA, cut_depth)
mount = s3d.at(mount, rx=90, x=0, y=side_y + cut_depth / 2, z=BASE_THICKNESS / 2)
s3d.cut(base, s3d.at(mount, on=s3d.grid(2, 1, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET)))
s3d.chamfer(base, CHAMFER_DIST, edges="top")
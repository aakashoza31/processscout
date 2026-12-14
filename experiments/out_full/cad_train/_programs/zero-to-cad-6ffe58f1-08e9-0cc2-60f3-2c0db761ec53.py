import sand3d as s3d

OVERALL_SIZE = 80
LENGTH = 100
WALL_THICKNESS = 5
SLOT_WIDTH = 20
SLOT_DEPTH = WALL_THICKNESS / 2
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 8
MOUNT_HOLE_SPACING = 40
RIB_THICKNESS = 3
RIB_HEIGHT = 10

inner_size = OVERALL_SIZE - 2 * WALL_THICKNESS
channel = s3d.box("Hollow channel", OVERALL_SIZE, OVERALL_SIZE, LENGTH)
s3d.cut(channel, s3d.box("Interior cutter", inner_size, inner_size, LENGTH + 2 * WALL_THICKNESS))
slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH * 2, SLOT_WIDTH, LENGTH + 2 * WALL_THICKNESS), x=OVERALL_SIZE / 2 - SLOT_DEPTH / 2)
s3d.cut(channel, slot)
s3d.hole(channel, MOUNT_HOLE_DIA, depth=OVERALL_SIZE + 2 * WALL_THICKNESS, on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).turn(rx=90))
rib = s3d.at(s3d.box("Internal rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH), x=OVERALL_SIZE / 2 - WALL_THICKNESS - RIB_THICKNESS / 2)
s3d.join(channel, rib)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)
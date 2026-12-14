import sand3d as s3d
OUTER_DIAMETER = 80.0
LENGTH = 80.0
WALL_THICKNESS = 5.0
THROUGH_HOLE_DIAMETER = 30.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 8.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0

shell = s3d.tube("shell", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH)
slots = s3d.box("side slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS)
slots = s3d.at(slots, x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, z=0)
s3d.cut(shell, slots, s3d.transform(s3d.copy(slots), mirror="x"))
rib_count = int((OUTER_DIAMETER - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.box("rib pocket", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(ribs, z=LENGTH - RIB_THICKNESS)
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=-(OUTER_DIAMETER / 2 - WALL_THICKNESS) + RIB_SPACING / 2)
s3d.cut(shell, s3d.at(ribs, on=rib_frames))
s3d.chamfer(shell, CHAMFER_SIZE, angle=10)

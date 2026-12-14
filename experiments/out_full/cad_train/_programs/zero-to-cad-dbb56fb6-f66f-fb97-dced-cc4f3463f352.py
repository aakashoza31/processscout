import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 70.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET = 10.0
NOTCH_DIA = 8.0
NOTCH_OFFSET = 15.0
CHAMFER_SIZE = 1.0
EPSILON = 0.2

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(base, NOTCH_DIA, on=(PLATE_LENGTH / 2 - NOTCH_OFFSET, 0))
s3d.cut(base, s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + RIB_HEIGHT), z=-(RIB_HEIGHT / 2)))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_OFFSET, PLATE_WIDTH - 2 * MOUNT_OFFSET))

rib_outer = s3d.box("rib outer", PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH, RIB_HEIGHT)
rib_inner = s3d.box("rib inner", PLATE_LENGTH, PLATE_WIDTH, RIB_HEIGHT + EPSILON)
s3d.cut(rib_outer, rib_inner)
s3d.at(rib_outer, z=PLATE_THICKNESS - EPSILON)
s3d.join(base, rib_outer)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
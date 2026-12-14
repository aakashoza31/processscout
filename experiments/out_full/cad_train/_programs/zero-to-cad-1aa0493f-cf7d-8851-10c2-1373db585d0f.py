import sand3d as s3d

WIDTH = 80.0
DEPTH = 12.0
HEIGHT = 6.0
OUTER_FILLET = 1.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 8.0
SLOT_FILLET = 0.8
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_DIA = 3.0
MOUNT_CBORE_DIA = 5.5
MOUNT_CBORE_DEPTH = 3.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0

part = s3d.extrude("part", s3d.rect(WIDTH, DEPTH, r=OUTER_FILLET), HEIGHT)
rib = s3d.at(s3d.extrude("rib", s3d.rect(WIDTH - 2 * RIB_THICKNESS, RIB_THICKNESS), RIB_HEIGHT), z=HEIGHT - RIB_HEIGHT / 2)
s3d.join(part, rib)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(2 * SLOT_WIDTH, SLOT_DEPTH, r=SLOT_FILLET), SLOT_LENGTH), x=WIDTH / 2, y=DEPTH / 2 - SLOT_DEPTH / 2, z=HEIGHT / 2 - SLOT_LENGTH / 2)
s3d.cut(part, slot)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), cbore=(MOUNT_CBORE_DIA, MOUNT_CBORE_DEPTH))
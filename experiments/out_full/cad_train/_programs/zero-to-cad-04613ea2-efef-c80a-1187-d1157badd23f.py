import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 8.0
EDGE_CHAMFER = 0.8
POCKET_DEPTH = PLATE_THICKNESS * 0.6
POCKET_WIDTH = 12.0
POCKET_LENGTH = 30.0

base = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("bottom"))
rib_pitch = RIB_WIDTH + RIB_SPACING
usable_width = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
rib_count = int((usable_width + RIB_SPACING) // rib_pitch)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(1, rib_count, 0, rib_pitch), z=PLATE_THICKNESS)
s3d.join(base, ribs)
import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 8.0
SLOT_LENGTH = 55.0
SLOT_WIDTH = 4.0
SLOT_GAP = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 4.0

slot_spacing = SLOT_LENGTH + SLOT_GAP
edge_margin = (PLATE_LENGTH - (4 * SLOT_LENGTH + 3 * SLOT_GAP)) / 2.0
slot_start = -PLATE_LENGTH / 2.0 + edge_margin + SLOT_LENGTH / 2.0
hole_offset_x = PLATE_LENGTH / 2.0 - MOUNT_HOLE_OFFSET
hole_offset_y = PLATE_WIDTH / 2.0 - MOUNT_HOLE_OFFSET

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, SLOT_WIDTH, on=s3d.grid(4, 1, slot_spacing).move(x=slot_start), depth=PLATE_THICKNESS + RIB_HEIGHT + PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * hole_offset_x, 2 * hole_offset_y), depth=PLATE_THICKNESS + RIB_HEIGHT + PLATE_THICKNESS)
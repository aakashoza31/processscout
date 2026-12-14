import sand3d as s3d

PLATE_WIDTH = 70.5
PLATE_TOP = 28.9
PLATE_BOTTOM = -28.9
CORNER_RADIUS = 5.0
PLATE_THICKNESS = 7.0
CENTRAL_HOLE_RADIUS = 11.5
CENTRAL_HOLE_Y = -6.7
SMALL_HOLE_RADIUS = 1.75
MOUNT_SPACING_X = 15.5
MOUNT_UPPER_Y = 8.8
MOUNT_LOWER_Y = -22.2
SLOT_WIDTH = 7.8
SLOT_HEIGHT = 8.5
SLOT_X = 26.9
SLOT_UPPER_Y = 5.05
SLOT_LOWER_Y = -13.05

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_TOP - PLATE_BOTTOM, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_RADIUS * 2, on=(0, CENTRAL_HOLE_Y))
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=s3d.grid(2, 2, 2 * MOUNT_SPACING_X, MOUNT_UPPER_Y - MOUNT_LOWER_Y).move(y=(MOUNT_UPPER_Y + MOUNT_LOWER_Y) / 2))
slots = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(slots, x=-SLOT_X, y=SLOT_UPPER_Y, z=-1), s3d.at(s3d.copy(slots), x=SLOT_X, y=SLOT_UPPER_Y, z=-1), s3d.at(s3d.copy(slots), x=-SLOT_X, y=SLOT_LOWER_Y, z=-1), s3d.at(s3d.copy(slots), x=SLOT_X, y=SLOT_LOWER_Y, z=-1))
s3d.delete(slots)
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=[(-26.9, -4.0), (26.9, -4.0), (-17.15, CENTRAL_HOLE_Y), (17.15, CENTRAL_HOLE_Y), (-26.9, SLOT_UPPER_Y), (26.9, SLOT_UPPER_Y)])
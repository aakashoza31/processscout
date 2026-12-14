import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 60
PLATE_THICKNESS = 5
RIB_WIDTH = 20
RIB_EXTRA_HEIGHT = 3
SLOT_WIDTH = 4
SLOT_LENGTH = 12
SLOT_SPACING = 20
SLOT_COUNT = 3
SLOT_MARGIN = 10
HOLE_DIAMETER = 6
HOLE_OFFSET = 12
EDGE_CHAMFER = 0.5

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", PLATE_WIDTH, RIB_WIDTH, RIB_EXTRA_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
slot_depth = PLATE_THICKNESS + RIB_EXTRA_HEIGHT
short_slots = s3d.extrude("short-side slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), slot_depth)
short_positions = s3d.grid(SLOT_COUNT, 1, SLOT_SPACING).move(y=PLATE_HEIGHT / 2 - SLOT_MARGIN) + s3d.grid(SLOT_COUNT, 1, SLOT_SPACING).move(y=-(PLATE_HEIGHT / 2 - SLOT_MARGIN))
s3d.cut(plate, s3d.at(short_slots, on=short_positions))
long_slots = s3d.extrude("long-side slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), slot_depth)
long_positions = s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(x=PLATE_WIDTH / 2 - SLOT_MARGIN) + s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(x=-(PLATE_WIDTH / 2 - SLOT_MARGIN))
s3d.cut(plate, s3d.at(long_slots, on=long_positions))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
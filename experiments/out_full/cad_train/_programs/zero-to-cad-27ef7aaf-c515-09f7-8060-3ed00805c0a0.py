import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 6.0
HOLE_EDGE_OFFSET = 10.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
slot_y = PLATE_WIDTH / 2 - HOLE_EDGE_OFFSET - SLOT_WIDTH / 2
slot_x = PLATE_LENGTH / 2 - HOLE_EDGE_OFFSET - SLOT_WIDTH / 2
horizontal = s3d.extrude("HorizontalSlot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS - 3)
vertical = s3d.extrude("VerticalSlot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS - 3)
s3d.cut(plate, s3d.at(horizontal, on=s3d.grid(1, 2, 0, 2 * slot_y)), s3d.at(vertical, on=s3d.grid(2, 1, 2 * slot_x, 0)))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_EDGE_OFFSET, PLATE_WIDTH - 2 * HOLE_EDGE_OFFSET))
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PLATE_WIDTH - 2 * HOLE_EDGE_OFFSET, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)
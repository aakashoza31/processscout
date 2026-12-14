import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
OUTER_CHAMFER = 1.0
HOLE_SPACING = 30.0
HOLE_DIAMETER = 6.0
CSK_DIAMETER = 10.0
CSK_ANGLE = 90.0
SIDE_RIB_WIDTH = 8.0
SIDE_RIB_HEIGHT = 2.0
SIDE_RIB_OFFSET = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 2.0

base = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
central_rib = s3d.extrude("central_rib", s3d.rect(PLATE_LENGTH, RIB_WIDTH, chamfer=OUTER_CHAMFER), RIB_HEIGHT)
s3d.at(central_rib, z=PLATE_THICKNESS)
s3d.join(base, central_rib)
side_rib_x = s3d.extrude("side_rib_x", s3d.rect(PLATE_LENGTH - 2 * SIDE_RIB_OFFSET, SIDE_RIB_WIDTH, chamfer=OUTER_CHAMFER), SIDE_RIB_HEIGHT)
s3d.at(side_rib_x, z=-SIDE_RIB_HEIGHT)
side_rib_y = s3d.extrude("side_rib_y", s3d.rect(SIDE_RIB_WIDTH, PLATE_WIDTH - 2 * SIDE_RIB_OFFSET, chamfer=OUTER_CHAMFER), SIDE_RIB_HEIGHT)
s3d.at(side_rib_y, z=-SIDE_RIB_HEIGHT)
s3d.join(base, side_rib_x, side_rib_y)
s3d.hole(base, HOLE_DIAMETER, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
horizontal_slots = s3d.extrude("horizontal_slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + PLATE_THICKNESS)
s3d.at(horizontal_slots, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(base, s3d.at(horizontal_slots, on=[s3d.Frame((0, PLATE_WIDTH / 2 - SLOT_WIDTH / 2, 0)), s3d.Frame((0, -PLATE_WIDTH / 2 + SLOT_WIDTH / 2, 0))]))
vertical_slots = s3d.extrude("vertical_slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + PLATE_THICKNESS)
s3d.at(vertical_slots, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(base, s3d.at(vertical_slots, on=[s3d.Frame((PLATE_LENGTH / 2 - SLOT_LENGTH / 2, 0, 0)), s3d.Frame((-PLATE_LENGTH / 2 + SLOT_LENGTH / 2, 0, 0))]))
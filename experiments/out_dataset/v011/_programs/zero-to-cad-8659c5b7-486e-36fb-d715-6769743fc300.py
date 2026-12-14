import sand3d as s3d

BRACKET_WIDTH = 60
BRACKET_HEIGHT = 40
BRACKET_THICKNESS = 8
REINFORCEMENT_LEG = 30
REINFORCEMENT_WIDTH = 12
REINFORCEMENT_EXTRA = 6
WIRE_SLOT_WIDTH = 10
WIRE_SLOT_HEIGHT = 20
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 15

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS)
vertical_x = BRACKET_WIDTH / 2 - REINFORCEMENT_WIDTH / 2
vertical_y = BRACKET_HEIGHT / 2 - REINFORCEMENT_LEG / 2
horizontal_x = BRACKET_WIDTH / 2 - REINFORCEMENT_LEG / 2
horizontal_y = BRACKET_HEIGHT / 2 - REINFORCEMENT_WIDTH / 2
vertical_bar = s3d.at(s3d.box("Vertical reinforcement", REINFORCEMENT_WIDTH, REINFORCEMENT_LEG, REINFORCEMENT_EXTRA), x=vertical_x, y=vertical_y)
horizontal_bar = s3d.at(s3d.box("Horizontal reinforcement", REINFORCEMENT_LEG, REINFORCEMENT_WIDTH, REINFORCEMENT_EXTRA), x=horizontal_x, y=horizontal_y)
s3d.join(plate, vertical_bar, horizontal_bar)
slot_depth = BRACKET_THICKNESS + REINFORCEMENT_EXTRA
slot = s3d.at(s3d.box("Wire slot", WIRE_SLOT_WIDTH, WIRE_SLOT_HEIGHT, slot_depth), z=-REINFORCEMENT_EXTRA)
s3d.cut(plate, slot)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, depth=slot_depth, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
rib_width = BRACKET_WIDTH - 2 * MOUNT_HOLE_OFFSET
rib_height = BRACKET_THICKNESS / 2
rib_y = BRACKET_HEIGHT / 2 - BRACKET_THICKNESS / 2
rib = s3d.at(s3d.box("Internal rib", rib_width, rib_height, BRACKET_THICKNESS), y=rib_y)
s3d.join(plate, rib)
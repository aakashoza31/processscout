import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 5
HEIGHT = 60
FILLET_RADIUS = 1.5
POCKET_DEPTH = 15
POCKET_WIDTH = 20
POCKET_LENGTH = 30
VENT_SLOT_WIDTH = 5
VENT_SLOT_HEIGHT = 20
NUM_VENT_SLOTS = 3
MOUNT_HOLE_DIA = 8

outer_diameter = 2 * OUTER_RADIUS
inner_diameter = outer_diameter - 2 * WALL_THICKNESS
slot_center_radius = OUTER_RADIUS - WALL_THICKNESS / 2
slot_depth = WALL_THICKNESS + 0.1

body = s3d.tube("shell", outer_diameter, inner_diameter, HEIGHT)
slot_tool = s3d.box("vent slot", slot_depth, VENT_SLOT_HEIGHT, VENT_SLOT_WIDTH)
slots = s3d.at(slot_tool, on=s3d.ring(NUM_VENT_SLOTS, slot_center_radius), z=HEIGHT / 2 - VENT_SLOT_WIDTH / 2)
s3d.cut(body, slots)
s3d.hole(body, MOUNT_HOLE_DIA, depth=WALL_THICKNESS + 0.2, on=s3d.ring(2, slot_center_radius))
s3d.fillet(body, FILLET_RADIUS, edges="top")
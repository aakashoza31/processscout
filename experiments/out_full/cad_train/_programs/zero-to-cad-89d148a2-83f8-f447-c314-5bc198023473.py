import sand3d as s3d

COVER_RADIUS = 45
COVER_HEIGHT = 30
WALL_THICKNESS = 2
CHAMFER_DISTANCE = 1.5
CABLE_SLOT_WIDTH = 10
CABLE_SLOT_HEIGHT = 5
HOLE_DIAMETER = 4
HOLE_SPACING = 20
NUM_HOLES = 5
VENT_HOLE_DIAMETER = 2
VENT_SPACING = 8
VENT_ROWS = 3
VENT_COLS = 6

outer_radius = COVER_RADIUS + WALL_THICKNESS
cavity_height = COVER_HEIGHT - 2 * WALL_THICKNESS
cutter_depth = COVER_HEIGHT + 2 * WALL_THICKNESS
cutter_margin = WALL_THICKNESS + CHAMFER_DISTANCE
cover = s3d.cylinder("Cover", 2 * outer_radius, COVER_HEIGHT)
s3d.chamfer(cover, CHAMFER_DISTANCE)
cavity = s3d.at(s3d.cylinder("Interior cavity cutter", 2 * COVER_RADIUS, cavity_height), z=WALL_THICKNESS)
s3d.chamfer(cavity, CHAMFER_DISTANCE)
s3d.cut(cover, cavity)
slot = s3d.at(s3d.box("Cable slot cutter", CABLE_SLOT_WIDTH, CABLE_SLOT_HEIGHT, COVER_HEIGHT + 2 * cutter_margin), x=COVER_RADIUS - WALL_THICKNESS / 2, y=-COVER_HEIGHT / 4)
s3d.cut(cover, slot)
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))
s3d.hole(cover, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING))
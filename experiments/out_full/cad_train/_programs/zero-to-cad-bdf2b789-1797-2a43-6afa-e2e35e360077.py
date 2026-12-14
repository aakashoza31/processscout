import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
OUTER_DEPTH = 40.0
WALL_THICKNESS = 2.5
FRONT_OPEN_WIDTH = 50.0
FRONT_OPEN_HEIGHT = 30.0
FRONT_CHAMFER = 1.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 2.0
VENT_SLOT_SPACING = 8.0
VENT_ROWS = 4
VENT_SLOT_DEPTH = WALL_THICKNESS
RECESS_WIDTH = 70.0
RECESS_DEPTH = 30.0
RECESS_HEIGHT = 5.0

cutter_extra = 2 * WALL_THICKNESS
body = s3d.box("Enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity_height = OUTER_HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.box("Cavity cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, cavity_height + cutter_extra), z=WALL_THICKNESS)
s3d.cut(body, cavity)
recess = s3d.at(s3d.box("Underside recess cutter", RECESS_WIDTH, RECESS_DEPTH, RECESS_HEIGHT + cutter_extra), z=-cutter_extra)
s3d.cut(body, recess)
front_depth = WALL_THICKNESS + cutter_extra
front = s3d.at(s3d.box("Front opening cutter", FRONT_OPEN_WIDTH, front_depth, FRONT_OPEN_HEIGHT), y=OUTER_DEPTH / 2 - front_depth / 2)
s3d.cut(body, front)
vent_cut_depth = VENT_SLOT_DEPTH + cutter_extra
vents = s3d.at(s3d.box("Vent cutter", vent_cut_depth, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=OUTER_WIDTH / 2 - vent_cut_depth / 2, z=OUTER_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)
vents = s3d.at(vents, on=s3d.grid(1, VENT_ROWS, VENT_SLOT_SPACING))
s3d.cut(body, vents)
s3d.chamfer(body, FRONT_CHAMFER, angle=30)

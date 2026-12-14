import sand3d as s3d

OUTER_X = 80.0
OUTER_Y = 50.0
OUTER_Z = 15.0
WALL_THICKNESS = 2.0
CAVITY_DEPTH = 8.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
VENT_HOLE_DIAMETER = 2.0
VENT_ROWS = 4
VENT_COLS = 6
VENT_SPACING_X = 10.0
VENT_SPACING_Y = 10.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 5.0

cutter_extra_depth = WALL_THICKNESS + CHAMFER_DISTANCE
cutter_bottom = WALL_THICKNESS + CAVITY_DEPTH - CAVITY_DEPTH - cutter_extra_depth
cutter_height = OUTER_Z - cutter_bottom + cutter_extra_depth
outer = s3d.extrude("enclosure", s3d.rect(OUTER_X, OUTER_Y, r=FILLET_RADIUS), OUTER_Z)
cavity_tool = s3d.at(s3d.extrude("cavity tool", s3d.rect(OUTER_X - 2 * WALL_THICKNESS, OUTER_Y - 2 * WALL_THICKNESS), cutter_height), z=cutter_bottom)
s3d.cut(outer, cavity_tool)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)

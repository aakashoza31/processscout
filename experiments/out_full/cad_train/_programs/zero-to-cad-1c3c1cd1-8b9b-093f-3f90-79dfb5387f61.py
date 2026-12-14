import sand3d as s3d

DOOR_WIDTH = 80.0
DOOR_HEIGHT = 120.0
DOOR_THICKNESS = 8.0
WALL_THICKNESS = 1.0
GASKET_GROOVE_DEPTH = 1.5
FILLET_RADIUS = 2.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HEAD_DIAMETER = 7.0
BOLT_HEAD_DEPTH = 2.5
BOLT_EDGE_OFFSET = 6.0
BOLT_COLUMNS = 2
BOLT_ROWS = 3

body = s3d.extrude("Door", s3d.rect(DOOR_WIDTH, DOOR_HEIGHT, r=FILLET_RADIUS), DOOR_THICKNESS)
cavity = s3d.extrude("Enclosed cavity", s3d.rect(DOOR_WIDTH - 2 * WALL_THICKNESS, DOOR_HEIGHT - 2 * WALL_THICKNESS, r=FILLET_RADIUS), DOOR_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove_width = DOOR_WIDTH - 2 * BOLT_EDGE_OFFSET
groove_height = DOOR_HEIGHT - 2 * BOLT_EDGE_OFFSET
groove_cutter_depth = GASKET_GROOVE_DEPTH + WALL_THICKNESS
groove = s3d.at(s3d.box("Gasket groove cutter", groove_width, groove_cutter_depth, groove_height), y=DOOR_HEIGHT / 2 - groove_cutter_depth / 2, z=DOOR_THICKNESS / 2)
s3d.cut(body, groove)
bolt_frames = [s3d.Frame((x, DOOR_HEIGHT / 2, DOOR_THICKNESS / 2), normal=(0, -1, 0)) for x in (-DOOR_WIDTH / 2 + BOLT_EDGE_OFFSET, DOOR_WIDTH / 2 - BOLT_EDGE_OFFSET)]
s3d.hole(body, BOLT_HOLE_DIAMETER, on=bolt_frames, cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH))
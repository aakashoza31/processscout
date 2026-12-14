import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_SPACING = 8.0
SET_SCREW_DIA = 4.0
SET_SCREW_DEPTH = 8.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.5

body = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=30)
s3d.hole(body, BRACKET_WIDTH / 3)

cavity_length = BRACKET_LENGTH - 2 * WALL_THICKNESS
cavity_width = BRACKET_WIDTH - 2 * WALL_THICKNESS
cavity_height = BRACKET_THICKNESS - 2 * WALL_THICKNESS
cavity_cutter_depth = cavity_height + WALL_THICKNESS
cavity = s3d.at(s3d.box("Interior cavity", cavity_length, cavity_width, cavity_cutter_depth), z=WALL_THICKNESS / 2)
s3d.cut(body, cavity)

num_ribs = int((BRACKET_LENGTH - 2 * WALL_THICKNESS + RIB_SPACING) // RIB_SPACING)
groove_cutter_depth = RIB_HEIGHT + WALL_THICKNESS
grooves = s3d.at(s3d.box("Interior groove", RIB_THICKNESS, RIB_HEIGHT, groove_cutter_depth), z=BRACKET_THICKNESS - RIB_HEIGHT / 2 - groove_cutter_depth / 2)
s3d.cut(body, s3d.at(grooves, on=s3d.grid(num_ribs, 1, RIB_SPACING)))

screw_x = -BRACKET_LENGTH / 2 + WALL_THICKNESS + SET_SCREW_DEPTH
s3d.hole(body, SET_SCREW_DIA, depth=SET_SCREW_DEPTH, on=(screw_x, 0))
s3d.soften(body, FILLET_RADIUS, angle=45)
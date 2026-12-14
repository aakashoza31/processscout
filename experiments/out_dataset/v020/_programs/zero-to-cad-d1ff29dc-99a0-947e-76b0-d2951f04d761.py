import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 45.0
PROFILE_THICKNESS = 20.0
BASE_DEPTH = 30.0
WALL_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 5.0

inner_profile = PROFILE_THICKNESS - 2 * WALL_THICKNESS
inner_leg_width = LEG_WIDTH - 2 * WALL_THICKNESS
inner_leg_length = LEG_LENGTH - 2 * WALL_THICKNESS
clearance = WALL_THICKNESS
hole_depth = PROFILE_THICKNESS + 2 * clearance
vert = s3d.at(s3d.box("vertical", PROFILE_THICKNESS, LEG_LENGTH, BASE_DEPTH), x=-LEG_WIDTH / 2, y=0)
horiz = s3d.at(s3d.box("horizontal", LEG_WIDTH, PROFILE_THICKNESS, BASE_DEPTH), x=PROFILE_THICKNESS / 2, y=LEG_LENGTH / 2 - PROFILE_THICKNESS / 2)
solid = s3d.join(vert, horiz)
inner_vert = s3d.at(s3d.box("inner vertical", inner_profile, inner_leg_length, BASE_DEPTH + 2 * clearance), x=-LEG_WIDTH / 2, y=0)
inner_horiz = s3d.at(s3d.box("inner horizontal", inner_leg_width, inner_profile, BASE_DEPTH + 2 * clearance), x=0, y=LEG_LENGTH / 2 - PROFILE_THICKNESS / 2)
void = s3d.join(inner_vert, inner_horiz)
s3d.cut(solid, void)
s3d.chamfer(solid, CHAMFER_SIZE, edges="vertical.side")
s3d.hole(solid, HOLE_DIAMETER, depth=hole_depth, on=s3d.Frame((-LEG_WIDTH / 2 + PROFILE_THICKNESS / 2, 0, BASE_DEPTH / 2), normal=(1, 0, 0)))
import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 40.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 5.0
WEB_THICKNESS = 4.0
WALL_THICKNESS = 1.0
HOLE_DIAMETER = 4.0
EDGE_CLEARANCE = 3.0
CHAMFER_SIZE = 0.5

outer_height = CHANNEL_HEIGHT + 2 * FLANGE_THICKNESS
half_flange = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
hole_offset = half_flange - EDGE_CLEARANCE - HOLE_DIAMETER / 2
shell_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
outer_profile = [(-half_flange, 0), (half_flange, 0), (half_flange, FLANGE_THICKNESS), (half_web, FLANGE_THICKNESS), (half_web, FLANGE_THICKNESS + CHANNEL_HEIGHT), (half_flange, FLANGE_THICKNESS + CHANNEL_HEIGHT), (half_flange, outer_height), (-half_flange, outer_height), (-half_flange, FLANGE_THICKNESS + CHANNEL_HEIGHT), (-half_web, FLANGE_THICKNESS + CHANNEL_HEIGHT), (-half_web, FLANGE_THICKNESS), (-half_flange, FLANGE_THICKNESS)]
inner_profile = [(-half_flange + WALL_THICKNESS, WALL_THICKNESS), (half_flange - WALL_THICKNESS, WALL_THICKNESS), (half_flange - WALL_THICKNESS, FLANGE_THICKNESS - WALL_THICKNESS), (half_web + WALL_THICKNESS, FLANGE_THICKNESS - WALL_THICKNESS), (half_web + WALL_THICKNESS, FLANGE_THICKNESS + CHANNEL_HEIGHT + WALL_THICKNESS), (half_flange - WALL_THICKNESS, FLANGE_THICKNESS + CHANNEL_HEIGHT + WALL_THICKNESS), (half_flange - WALL_THICKNESS, outer_height - WALL_THICKNESS), (-half_flange + WALL_THICKNESS, outer_height - WALL_THICKNESS), (-half_flange + WALL_THICKNESS, FLANGE_THICKNESS + CHANNEL_HEIGHT + WALL_THICKNESS), (-half_web - WALL_THICKNESS, FLANGE_THICKNESS + CHANNEL_HEIGHT + WALL_THICKNESS), (-half_web - WALL_THICKNESS, FLANGE_THICKNESS - WALL_THICKNESS), (-half_flange + WALL_THICKNESS, FLANGE_THICKNESS - WALL_THICKNESS)]
body = s3d.extrude("I section shell", s3d.poly(outer_profile), CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude("Shell cavity", s3d.poly(inner_profile), shell_length), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=[(-hole_offset, outer_height / 2), (hole_offset, outer_height / 2), (-hole_offset, FLANGE_THICKNESS / 2), (hole_offset, FLANGE_THICKNESS / 2)])
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=30)
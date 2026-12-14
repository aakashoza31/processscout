import sand3d as s3d

BASE_RADIUS = 20.0
WALL_THICKNESS = 5.0
PITCH = 8.0
TURNS = 6
FLANGE_THICKNESS = 6.0
FLANGE_RADIUS = 30.0
HOLE_DIAMETER = 5.0
HOLE_CIRCLE_RADIUS = 22.0
HOLE_COUNT = 4
CHAMFER_SIZE = 0.8

TOTAL_HEIGHT = TURNS * PITCH
OUTER_RADIUS = BASE_RADIUS + WALL_THICKNESS

body = s3d.at(s3d.tube("bellows", 2 * OUTER_RADIUS, 2 * BASE_RADIUS, TOTAL_HEIGHT), z=FLANGE_THICKNESS)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=1.0)
bottom_flange = s3d.at(s3d.cylinder("bottom flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=0)
top_flange = s3d.at(s3d.cylinder("top flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=FLANGE_THICKNESS + TOTAL_HEIGHT)
s3d.join(body, bottom_flange, top_flange)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=TOTAL_HEIGHT + FLANGE_THICKNESS)
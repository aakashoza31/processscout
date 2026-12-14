import sand3d as s3d
MAIN_HALF = 79.375
MAIN_SIZE = 2 * MAIN_HALF
MAIN_DEPTH = 85.725
FLANGE_HALF_X = 107.95
FLANGE_HALF_Y = 25.4
FLANGE_THICKNESS = 3.175
SIDE_INNER = 95.25
SIDE_OUTER = 107.95
SIDE_WIDTH = SIDE_OUTER - SIDE_INNER
SIDE_HALF_Y = 79.375
SIDE_HEIGHT = 120.65
HOLE_RADIUS = 6.35
HOLE_X = 95.25
HOLE_Y = 57.15

main_body = s3d.box("main_body", MAIN_SIZE, MAIN_SIZE, MAIN_DEPTH)
flange = s3d.at(s3d.box("flange", 2 * FLANGE_HALF_X, 2 * FLANGE_HALF_Y, FLANGE_THICKNESS), z=MAIN_DEPTH)
s3d.join(main_body, flange)
sides = s3d.at(s3d.box("side_members", SIDE_WIDTH, 2 * SIDE_HALF_Y, SIDE_HEIGHT), x=SIDE_INNER + SIDE_WIDTH / 2, z=MAIN_DEPTH)
other_side = s3d.transform(s3d.copy(sides), mirror="x")
s3d.join(main_body, sides, other_side)
s3d.hole(main_body, 2 * HOLE_RADIUS, depth=SIDE_HEIGHT + 2 * FLANGE_THICKNESS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y).move(z=MAIN_DEPTH + SIDE_HEIGHT / 2))
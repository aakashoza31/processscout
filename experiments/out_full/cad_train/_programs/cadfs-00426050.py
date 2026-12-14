import sand3d as s3d

OUTER_HALF_X = 127.0
OUTER_HALF_Y = 85.0
BASE_THICKNESS = 3.0
INNER_HALF_X = 119.0
INNER_HALF_Y = 75.0
INNER_DEPTH = 10.0
EDGE_RADIUS = 3.0
ROUND_HOLE_RADIUS = 2.27
ROUND_HOLE_X = 34.48
ROUND_HOLE_Y_TOP = 26.85
ROUND_HOLE_Y_BOTTOM = -23.15
SQUARE_HOLE_SIDE = 10.0
PAD_HEIGHT = 1.0
PAD_TOP_HALF_X = 32.5
PAD_TOP_Y0 = 38.84
PAD_TOP_Y1 = 64.84
PAD_SIDE_X0 = 76.7
PAD_SIDE_X1 = 103.3
PAD_SIDE_HALF_Y = 32.5

body = s3d.box("outer rim", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, BASE_THICKNESS)
inner = s3d.at(s3d.box("inner body", 2 * INNER_HALF_X, 2 * INNER_HALF_Y, INNER_DEPTH), z=BASE_THICKNESS - INNER_DEPTH)
s3d.join(body, inner)
s3d.fillet(body, EDGE_RADIUS, edges="all")
s3d.hole(body, 2 * ROUND_HOLE_RADIUS, on=[s3d.Frame((-ROUND_HOLE_X, ROUND_HOLE_Y_TOP, 0)), s3d.Frame((ROUND_HOLE_X, ROUND_HOLE_Y_TOP, 0)), s3d.Frame((-ROUND_HOLE_X, ROUND_HOLE_Y_BOTTOM, 0)), s3d.Frame((ROUND_HOLE_X, ROUND_HOLE_Y_BOTTOM, 0))])
square_centers = [s3d.Frame((-32.5, 51.84, 0)), s3d.Frame((-90.0, -32.5, 0)), s3d.Frame((32.5, -51.84, 0)), s3d.Frame((90.0, 32.5, 0))]
s3d.pocket(body, s3d.rect(SQUARE_HOLE_SIDE, SQUARE_HOLE_SIDE), depth=INNER_DEPTH + BASE_THICKNESS + 2.0, on=square_centers)

pads = [
    s3d.at(s3d.box("top pad", 2 * PAD_TOP_HALF_X, PAD_TOP_Y1 - PAD_TOP_Y0, PAD_HEIGHT), y=(PAD_TOP_Y0 + PAD_TOP_Y1) / 2, z=BASE_THICKNESS),
    s3d.at(s3d.box("side pad", PAD_SIDE_X1 - PAD_SIDE_X0, 2 * PAD_SIDE_HALF_Y, PAD_HEIGHT), x=(PAD_SIDE_X0 + PAD_SIDE_X1) / 2, z=BASE_THICKNESS),
    s3d.at(s3d.box("bottom pad", 2 * PAD_TOP_HALF_X, PAD_TOP_Y1 - PAD_TOP_Y0, PAD_HEIGHT), y=-(PAD_TOP_Y0 + PAD_TOP_Y1) / 2, z=BASE_THICKNESS),
    s3d.at(s3d.box("left pad", PAD_SIDE_X1 - PAD_SIDE_X0, 2 * PAD_SIDE_HALF_Y, PAD_HEIGHT), x=-(PAD_SIDE_X0 + PAD_SIDE_X1) / 2, z=BASE_THICKNESS),
]
s3d.join(body, pads)
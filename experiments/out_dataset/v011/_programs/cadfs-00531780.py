import sand3d as s3d

OUTER_WIDTH = 36.0
OUTER_DEPTH = 16.0
OUTER_HEIGHT = 48.0
WALL_THICKNESS = 1.6
SIDE_WALL_WIDTH = 1.6
INNER_WIDTH = OUTER_WIDTH - 2.0 * SIDE_WALL_WIDTH
INNER_DEPTH = OUTER_DEPTH - WALL_THICKNESS
CENTRAL_RADIUS = 8.5
SMALL_RADIUS = 2.0
SMALL_HOLE_X = 11.5
SMALL_HOLE_Z = 11.0

body = s3d.box("ChannelBody", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.pocket(body, s3d.rect(INNER_WIDTH, OUTER_HEIGHT), depth=INNER_DEPTH, on=s3d.bbox(body, "-Y"))
front = s3d.bbox(body, "+Y")
s3d.hole(body, 2.0 * CENTRAL_RADIUS, on=front)
s3d.hole(body, 2.0 * SMALL_RADIUS, on=s3d.grid(2, 2, 2.0 * SMALL_HOLE_X, 2.0 * SMALL_HOLE_Z, on=front))
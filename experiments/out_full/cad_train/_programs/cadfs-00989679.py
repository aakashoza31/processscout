import sand3d as s3d

PLATE_WIDTH = 86.2
PLATE_HEIGHT = 97.5
PLATE_DEPTH = 17.4
OUTER_EDGE_RADIUS = 4.6
FRONT_EDGE_RADIUS = 1.0
POCKET_DEPTH = 4.0
SQUARE_WIDTH = 5.0
SQUARE_HEIGHT = 7.0
SQUARE_X = 18.0
ROUND_POCKET_DIAMETER = 4.5
ROUND_POCKET_X = 16.5
ROUND_POCKET_Z = 17.55

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
plate = s3d.transform(plate, rx=90, y=PLATE_DEPTH / 2, z=PLATE_HEIGHT / 2)
plate = s3d.fillet(plate, OUTER_EDGE_RADIUS)
front = plate.face("bottom")
rect_frames = s3d.grid(2, 2, 2 * SQUARE_X, 24, on=front)
plate = s3d.pocket(plate, s3d.rect(SQUARE_WIDTH, SQUARE_HEIGHT), depth=POCKET_DEPTH, on=rect_frames)
round_frames = s3d.grid(2, 1, 2 * ROUND_POCKET_X, on=front).move(y=ROUND_POCKET_Z)
plate = s3d.pocket(plate, s3d.circle(ROUND_POCKET_DIAMETER), depth=POCKET_DEPTH, on=round_frames)
plate = s3d.soften(plate, FRONT_EDGE_RADIUS, angle=35)
import sand3d as s3d

PLATE_HALF_X = 50.08
PLATE_HALF_Y = 28.67
PLATE_THICKNESS = 1.0
POST_X = 45.91
POST_Y = 26.92
POST_RADIUS = 0.75
POST_HEIGHT = 50.0
COLLAR_OUTER_RADIUS = 1.16
COLLAR_HEIGHT = 5.0

plate = s3d.box("SingleClosedSolid", 2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, PLATE_THICKNESS)
collars = s3d.at(s3d.cylinder("collar", 2 * COLLAR_OUTER_RADIUS, COLLAR_HEIGHT), on=s3d.grid(2, 2, 2 * POST_X, 2 * POST_Y).move(x=0, y=0), z=0)
posts = s3d.at(s3d.cylinder("post", 2 * POST_RADIUS, POST_HEIGHT), on=s3d.grid(2, 2, 2 * POST_X, 2 * POST_Y), z=0)
s3d.join(plate, collars, posts)
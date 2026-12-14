import sand3d as s3d
LEFT_CENTER_X = -6.5
RIGHT_CENTER_X = 6.5
BODY_RADIUS = 6.5
POST_RADIUS = 2.0
COLLAR_RADIUS = 2.2
BODY_HEIGHT = 2.0
LOWER_POST_DEPTH = 3.0
COLLAR_HEIGHT = 2.0
CHAMFER_WIDTH = 0.5
solid = s3d.extrude("body", s3d.slot(2 * BODY_RADIUS + RIGHT_CENTER_X - LEFT_CENTER_X, 2 * BODY_RADIUS), BODY_HEIGHT)
posts = s3d.at(s3d.cylinder("post", 2 * POST_RADIUS, LOWER_POST_DEPTH + BODY_HEIGHT), on=[s3d.Frame((LEFT_CENTER_X, 0, -LOWER_POST_DEPTH)), s3d.Frame((RIGHT_CENTER_X, 0, -LOWER_POST_DEPTH))])
s3d.join(solid, posts)
collars = s3d.at(s3d.cylinder("collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), on=[s3d.Frame((LEFT_CENTER_X, 0, -LOWER_POST_DEPTH - COLLAR_HEIGHT)), s3d.Frame((RIGHT_CENTER_X, 0, -LOWER_POST_DEPTH - COLLAR_HEIGHT))])
s3d.join(solid, collars)
s3d.chamfer(solid, CHAMFER_WIDTH, angle=25)
s3d.transform(solid, z=LOWER_POST_DEPTH + COLLAR_HEIGHT)
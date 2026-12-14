import sand3d as s3d

OUTER_MAJOR_RADIUS = 70.0
OUTER_MINOR_RADIUS = 41.0
INNER_MAJOR_RADIUS = 67.8
INNER_MINOR_RADIUS = 39.0
BASE_HEIGHT = 17.0
FLOOR_THICKNESS = 2.0
WALL_DEPTH = BASE_HEIGHT - FLOOR_THICKNESS
POST_RADIUS = 2.5

body = s3d.extrude("EllipticalBody", s3d.ellipse(2 * OUTER_MINOR_RADIUS, 2 * OUTER_MAJOR_RADIUS), BASE_HEIGHT)
cavity = s3d.at(s3d.extrude("InnerCavity", s3d.ellipse(2 * INNER_MINOR_RADIUS, 2 * INNER_MAJOR_RADIUS), BASE_HEIGHT), z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
# Post centres relative to the centred tray, rounded to 0.01 mm.
POST_CENTRES = [
    (-21.13, 53.43, FLOOR_THICKNESS),
    (21.16, 53.32, FLOOR_THICKNESS),
    (-20.07, -54.47, FLOOR_THICKNESS),
    (21.11, -53.27, FLOOR_THICKNESS),
]
posts = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, WALL_DEPTH), on=[s3d.Frame(point) for point in POST_CENTRES])
s3d.join(body, posts)
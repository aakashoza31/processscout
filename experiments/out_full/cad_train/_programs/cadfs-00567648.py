import sand3d as s3d
OUTER_RADIUS = 11.5
INNER_RADIUS = 10.25
POST_RADIUS = 1.25
BASE_THICKNESS = 2.0
WALL_HEIGHT = 15.0
TOTAL_HEIGHT = BASE_THICKNESS + WALL_HEIGHT

base = s3d.cylinder("cup base", 2 * OUTER_RADIUS, BASE_THICKNESS)
wall = s3d.tube("cup wall", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, WALL_HEIGHT)
wall = s3d.at(wall, z=BASE_THICKNESS)
post = s3d.cylinder("central post", 2 * POST_RADIUS, WALL_HEIGHT)
post = s3d.at(post, z=BASE_THICKNESS)
s3d.join(base, wall, post)
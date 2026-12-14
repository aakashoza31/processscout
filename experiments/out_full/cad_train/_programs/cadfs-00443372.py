import sand3d as s3d

OUTER_RADIUS = 25
INNER_RADIUS = 23
FLOOR_THICKNESS = 5
WALL_HEIGHT = 25
FLOOR_OVERLAP = 0.01
# Rounded measured post centres (x, y) and radii, in millimetres.
POST_LAYOUT = [(-8.04, -7.71, 6.83), (6.03, 11.06, 6.04), (-13.07, 10.72, 4.80), (10.72, -9.05, 3.56)]

cup = s3d.cylinder("Cup", INNER_RADIUS * 2, FLOOR_THICKNESS)
wall = s3d.tube("Wall", OUTER_RADIUS * 2, INNER_RADIUS * 2, WALL_HEIGHT - FLOOR_THICKNESS + FLOOR_OVERLAP)
wall = s3d.at(wall, z=FLOOR_THICKNESS - FLOOR_OVERLAP)
s3d.join(cup, wall)
for x, y, radius in POST_LAYOUT:
    post = s3d.cylinder("Post", radius * 2, WALL_HEIGHT - FLOOR_THICKNESS + FLOOR_OVERLAP)
    post = s3d.at(post, x=x, y=y, z=FLOOR_THICKNESS - FLOOR_OVERLAP)
    s3d.join(cup, post)
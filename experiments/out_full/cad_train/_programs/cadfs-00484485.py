import sand3d as s3d

OUTER_RADIUS = 7.9375
INNER_RADIUS = 6.3119
WALL_HEIGHT = 9.525
HOLE_RADIUS = 2.159
HOLE_CENTER_HEIGHT = 4.7625

body = s3d.tube("AnnularBody", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, WALL_HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.at(s3d.Frame((0, 0, HOLE_CENTER_HEIGHT), normal=(0, 1, 0))))
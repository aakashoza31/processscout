import sand3d as s3d

HALF_WIDTH = 19.05
WIDTH = 2 * HALF_WIDTH
DEPTH = 762
OFFSET = 25.4
HOLE_RADIUS = 3.175
FIRST_HEIGHT = 25.4
SECOND_HEIGHT = 50.8

body = s3d.box("Square_prism", WIDTH, WIDTH, DEPTH)
body = s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, FIRST_HEIGHT), normal=(0, 1, 0)))
body = s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, SECOND_HEIGHT), normal=(1, 0, 0)))
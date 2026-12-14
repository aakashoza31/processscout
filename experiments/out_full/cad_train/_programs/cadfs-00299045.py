import sand3d as s3d

WIDTH = 101.6
HEIGHT = 63.5
DEPTH = 38.1
NOTCH_RADIUS = 25.4
CUT_DEPTH = 25.4

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
s3d.hole(body, NOTCH_RADIUS * 2, depth=CUT_DEPTH, on=[(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2)])
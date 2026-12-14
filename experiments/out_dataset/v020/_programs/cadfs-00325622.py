import sand3d as s3d

LENGTH = 20.0
WIDTH = 10.0
HEIGHT = 10.0
HOLE_RADIUS = 1.0
HOLE_OFFSET = 5.0
CUT_DEPTH = 25.0

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, on=[s3d.Frame((-LENGTH / 2 + HOLE_OFFSET, -WIDTH / 2 + HOLE_OFFSET, HEIGHT))])
s3d.hole(body, 2 * HOLE_RADIUS, on=[s3d.Frame((LENGTH / 2, 0, HEIGHT / 2), normal=(0, -1, 0))])
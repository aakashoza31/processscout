import sand3d as s3d

LENGTH = 150
WIDTH = 140
HEIGHT = 86
POCKET_CENTER_X = 65
POCKET_CENTER_Y = 70
POCKET_RADIUS = 60
POCKET_DEPTH = 3
HOLE_RADIUS = 1.5
HOLE_DEPTH = 10

body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
s3d.pocket(body, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_CENTER_X - LENGTH / 2, POCKET_CENTER_Y - WIDTH / 2, HEIGHT)))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[s3d.Frame((-69, -70, 80), normal=(0, -1, 0)), s3d.Frame((-69, -70, 16), normal=(0, -1, 0)), s3d.Frame((69, -70, 80), normal=(0, -1, 0)), s3d.Frame((45, -70, 6), normal=(0, -1, 0))])
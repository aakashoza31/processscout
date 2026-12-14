import sand3d as s3d

LENGTH = 45.0
WIDTH = 10.0
HEIGHT = 15.0
HOLE_COUNT = 5
HOLE_SPACING = 7.0
FIRST_HOLE_X = -15.5
FIRST_HOLE_RADIUS = 1.0
HOLE_RADIUS_STEP = 0.5

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
for index in range(HOLE_COUNT):
    x = FIRST_HOLE_X + index * HOLE_SPACING
    radius = FIRST_HOLE_RADIUS + index * HOLE_RADIUS_STEP
    s3d.hole(part, 2 * radius, on=(x, 0, 0))
    s3d.hole(part, 2 * radius, on=s3d.Frame((x, 0, HEIGHT / 2), normal=(0, 1, 0)))
import sand3d as s3d

WIDTH = 10.0
HEIGHT = 30.0
LENGTH = 77.0
HOLE_RADIUS = 1.0
HOLE_MARGIN = 8.5
HOLE_SPACING = LENGTH - 2.0 * HOLE_MARGIN

body = s3d.box("Body", WIDTH, HEIGHT, LENGTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(1, 2, 0, HOLE_SPACING).turn(rx=90).move(z=HOLE_MARGIN))
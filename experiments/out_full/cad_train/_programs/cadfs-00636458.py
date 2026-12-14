import sand3d as s3d

WIDTH = 635.0
HEIGHT = 635.0
CORNER_RADIUS = 25.4
LENGTH = 3556.0
LARGE_HOLE_RADIUS = 152.4
SMALL_HOLE_RADIUS = 107.95
LARGE_HOLE_LOW_Z = 355.6
LARGE_HOLE_HIGH_Z = 3200.4
SMALL_HOLE_Z = 1778.0

body = s3d.extrude("Body", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), LENGTH)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=s3d.Frame((0, 0, LARGE_HOLE_LOW_Z), normal=(0, 1, 0)))
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=s3d.Frame((0, 0, LARGE_HOLE_HIGH_Z), normal=(0, 1, 0)))
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=s3d.Frame((0, 0, SMALL_HOLE_Z), normal=(0, 1, 0)))
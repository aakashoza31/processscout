import sand3d as s3d

LENGTH = 101.6
WIDTH = 63.5
HEIGHT = 38.1
CORNER_RADIUS = 6.35
HOLE_DIAMETER = 12.7
HOLE_Z = 25.4

body = s3d.extrude("RoundedBody", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
hole_frame = s3d.Frame((0, -WIDTH / 2, HOLE_Z), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, depth=WIDTH + 2, on=hole_frame)
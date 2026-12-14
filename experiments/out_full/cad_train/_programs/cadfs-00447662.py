import sand3d as s3d

SIDE = 76.2
CORNER_RADIUS = 12.7
HOLE_RADIUS = 10.16
HOLE_DIAMETER = 2 * HOLE_RADIUS
HOLE_LENGTH = SIDE + 2 * CORNER_RADIUS

part = s3d.extrude("RoundedBlock", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), SIDE)
s3d.hole(part, HOLE_DIAMETER)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, -SIDE / 2, SIDE / 2), normal=(0, 1, 0)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((-SIDE / 2, 0, SIDE / 2), normal=(1, 0, 0)))
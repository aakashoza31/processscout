import sand3d as s3d

SIDE = 50.8
HOLE_DIAMETER = 25.4
EDGE_RADIUS = 5.08

part = s3d.box("Rounded three-way bored block", SIDE, SIDE, SIDE)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE / 2)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, SIDE / 2, SIDE / 2), normal=(0, 1, 0)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((SIDE / 2, 0, SIDE / 2), normal=(1, 0, 0)))
s3d.chamfer(part, EDGE_RADIUS, angle=30)
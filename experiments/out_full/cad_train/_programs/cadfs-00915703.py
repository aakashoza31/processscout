import sand3d as s3d

SIDE = 25.4
HOLE_RADIUS = 2.54
HOLE_DEPTH = 5.08

part = s3d.box("Perforated block", SIDE, SIDE, SIDE)
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, SIDE), normal=(0, 0, 1)))
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
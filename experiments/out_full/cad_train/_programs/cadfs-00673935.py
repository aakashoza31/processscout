import sand3d as s3d

SIDE_LENGTH = 40
HOLE_DIAMETER = 10
HOLE_DEPTH = 10

part = s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[
    s3d.Frame((20, 0, 20), normal=(-1, 0, 0)),
    s3d.Frame((-20, 0, 20), normal=(1, 0, 0)),
    s3d.Frame((0, 20, 20), normal=(0, -1, 0)),
    s3d.Frame((0, -20, 20), normal=(0, 1, 0)),
    s3d.Frame((0, 0, 40), normal=(0, 0, -1)),
    s3d.Frame((0, 0, 0), normal=(0, 0, 1)),
])

import sand3d as s3d

SIDE = 25
TOP_HOLE_RADIUS = 4
TOP_HOLE_DEPTH = 12.5
SIDE_HOLE_RADIUS = 1.5
SIDE_HOLE_DEPTH = 5
END_HOLE_DEPTH = 6
THROUGH_HOLE_RADIUS = 5.05

part = s3d.box("Part", SIDE, SIDE, SIDE)
s3d.hole(part, TOP_HOLE_RADIUS * 2, depth=TOP_HOLE_DEPTH, on=s3d.Frame((0, 6.5, SIDE)))
s3d.hole(part, SIDE_HOLE_RADIUS * 2, depth=END_HOLE_DEPTH, on=s3d.Frame((0, SIDE / 2, 8.5), normal=(0, 1, 0)))
s3d.hole(part, SIDE_HOLE_RADIUS * 2, depth=SIDE_HOLE_DEPTH, on=s3d.grid(2, 2, 10, 10, on=s3d.Frame((0, -4.7, 7.5), normal=(1, 0, 0))))
s3d.hole(part, THROUGH_HOLE_RADIUS * 2, on=s3d.Frame((0, -4.7, SIDE / 2), normal=(1, 0, 0)))
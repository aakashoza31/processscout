import sand3d as s3d
SIDE_LENGTH = 25.4
HOLE_DIAMETER = 22.86
HALF_SIDE = SIDE_LENGTH / 2
part = s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE_LENGTH)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((-HALF_SIDE, 0, HALF_SIDE), normal=(1, 0, 0)))
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, -HALF_SIDE, HALF_SIDE), normal=(0, 1, 0)))
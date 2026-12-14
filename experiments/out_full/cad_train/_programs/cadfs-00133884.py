import sand3d as s3d

LENGTH = 2400
SIDE = 60
HOLE_DIAMETER = 5
HOLE_POSITIONS = [30, 1200, 1770, 2370]

part = s3d.box("Part", SIDE, SIDE, LENGTH)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((0, 0, z), (1, 0, 0)) for z in HOLE_POSITIONS])
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((0, 0, z), (0, 1, 0)) for z in HOLE_POSITIONS])
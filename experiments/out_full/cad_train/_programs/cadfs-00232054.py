import sand3d as s3d

CUBE_SIDE = 76.2
HOLE_DIAMETER = 25.4

part = s3d.box("Part", CUBE_SIDE, CUBE_SIDE, CUBE_SIDE)
center = (0, 0, CUBE_SIDE / 2)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame(center), s3d.Frame(center, normal=(0, 1, 0)), s3d.Frame(center, normal=(1, 0, 0))])
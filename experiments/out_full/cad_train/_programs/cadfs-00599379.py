import sand3d as s3d

SIDE = 20.0
LENGTH = 492.0
HOLE_DIAMETER = 5.0

part = s3d.box("Part", SIDE, SIDE, LENGTH)
heights = [7.0, 95.127, 246.0, 396.873, 485.0]
x_frames = [s3d.Frame((0, 0, z), normal=(1, 0, 0), up=(0, 0, 1)) for z in heights]
y_frames = [s3d.Frame((0, 0, z), normal=(0, 1, 0), up=(0, 0, 1)) for z in heights]
s3d.hole(part, HOLE_DIAMETER, on=x_frames)
s3d.hole(part, HOLE_DIAMETER, on=y_frames)

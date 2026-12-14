import sand3d as s3d

WIDTH = 25.0952
HEIGHT = 12.192
LENGTH = 66.8274
CHAMFER = 1.778
SMALL_HOLE_RADIUS = 2.0193
END_HOLE_RADIUS = 2.0193
TOP_HOLE_RADIUS = 4.7625
SMALL_HOLE_SPACING = 12.7
END_HOLE_SPACING = 9.8552
END_HOLE_Y = -1.8288
TOP_HOLE_Z = 42.6974
SMALL_HOLE_DEPTH = 25.4
END_HOLE_DEPTH = 19.05

part = s3d.extrude("ParametricPart", s3d.poly([(-HEIGHT / 2, 0), (HEIGHT / 2, 0), (HEIGHT / 2, LENGTH), (-HEIGHT / 2 + CHAMFER, LENGTH), (-HEIGHT / 2, LENGTH - CHAMFER)]), WIDTH, both=True, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(part, SMALL_HOLE_RADIUS * 2, depth=SMALL_HOLE_DEPTH, on=s3d.grid(2, 1, SMALL_HOLE_SPACING))
s3d.hole(part, END_HOLE_RADIUS * 2, depth=END_HOLE_DEPTH, on=s3d.grid(2, 1, END_HOLE_SPACING).move(y=END_HOLE_Y, z=LENGTH))
s3d.hole(part, TOP_HOLE_RADIUS * 2, on=s3d.Frame((0, HEIGHT / 2, TOP_HOLE_Z), normal=(0, -1, 0), up=(0, 0, 1)))
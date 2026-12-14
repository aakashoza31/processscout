import sand3d as s3d

CUBE_SIDE = 508.0
HOLE_DIAMETER = 88.9
HOLE_DEPTH = 25.4
HOLE_SPACING = 254.0

part = s3d.box("ParametricPart", CUBE_SIDE, CUBE_SIDE, CUBE_SIDE)
a = HOLE_SPACING / 2
b = CUBE_SIDE / 2
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-b, -a, b-a), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-b, -a, b+a), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-b, a, b-a), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-b, a, b+a), normal=(-1, 0, 0), up=(0, 0, 1))])
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((b, -a, b-a), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((b, -a, b), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((b, -a, b+a), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((b, a, b-a), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((b, a, b), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((b, a, b+a), normal=(1, 0, 0), up=(0, 0, 1))])
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-a, -b, b-a), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((0, -b, b), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((a, -b, b+a), normal=(0, -1, 0), up=(0, 0, 1))])
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-a, b, b-a), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((-a, b, b+a), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((0, b, b), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((a, b, b-a), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((a, b, b+a), normal=(0, 1, 0), up=(0, 0, 1))])
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-a, a, 0), normal=(0, 0, -1), up=(0, 1, 0)), s3d.Frame((a, -a, 0), normal=(0, 0, -1), up=(0, 1, 0))])
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-a, a, CUBE_SIDE), normal=(0, 0, 1), up=(0, 1, 0)), s3d.Frame((a, -a, CUBE_SIDE), normal=(0, 0, 1), up=(0, 1, 0))])
import sand3d as s3d

BASE_WIDTH = 35.24
BASE_HEIGHT = 38.08
BASE_DEPTH = 25.0
CUT_DEPTH = 10.0

base = s3d.box("Part", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
profile = s3d.poly([(-BASE_WIDTH / 2, BASE_DEPTH / 2), (-17.62, BASE_DEPTH), (-BASE_WIDTH / 2, 37.98), (-11.51, 37.98)])
cutter = s3d.extrude("CutTool", profile, CUT_DEPTH, on=s3d.Frame((0, -BASE_HEIGHT / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(base, cutter)
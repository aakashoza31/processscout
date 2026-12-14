import sand3d as s3d

SIDE = 40.0
INNER_OFFSET = 2.0
INNER_SIDE = SIDE - 2.0 * INNER_OFFSET
LENGTH = 1000.0
EXTRUDE_OFFSET = 25.0
POCKET_DEPTH = 25.0
CHAMFER_WIDTH = 40.0

profile = s3d.poly([(-SIDE / 2, CHAMFER_WIDTH), (-SIDE / 2, LENGTH - CHAMFER_WIDTH), (SIDE / 2, LENGTH), (SIDE / 2, 0)])
bar = s3d.extrude("ParametricBar", profile, SIDE, on=s3d.Frame((0, -SIDE / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
cutter = s3d.at(s3d.box("EndPocketCutter", INNER_SIDE, INNER_SIDE, POCKET_DEPTH), x=0, y=0, z=LENGTH - POCKET_DEPTH)
s3d.cut(bar, cutter)
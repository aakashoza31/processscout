import sand3d as s3d

WIDTH = 80
BACK_HEIGHT = 60
FRONT_HEIGHT = 40
FRONT_HEIGHT_OFFSET = -10
BACK_DEPTH = 20
EDGE_CHAMFER = 0.5
HOLE_DIAMETER = 5
HOLE_SPACING_X = 30
HOLE_SPACING_Y = 20
HOLE_COUNT_X = 2
HOLE_COUNT_Y = 2
RIB_WIDTH = 10
RIB_HEIGHT = 40
RIB_THICKNESS = 4

back = s3d.at(s3d.rect(WIDTH, BACK_HEIGHT), on=s3d.Frame((0, BACK_DEPTH / 2, BACK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
front = s3d.at(s3d.rect(WIDTH, FRONT_HEIGHT), on=s3d.Frame((0, -BACK_DEPTH / 2, BACK_HEIGHT / 2 + FRONT_HEIGHT_OFFSET), normal=(0, 1, 0), up=(0, 0, 1)))
base = s3d.loft("BracketBase", back, front)
s3d.chamfer(base, EDGE_CHAMFER)
s3d.hole(base, HOLE_DIAMETER, depth=BACK_DEPTH + 2, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, -BACK_DEPTH / 2, BACK_HEIGHT / 2 + FRONT_HEIGHT_OFFSET), normal=(0, 1, 0), up=(0, 0, 1))))
rib = s3d.at(s3d.box("MountingRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=BACK_DEPTH / 2 + RIB_THICKNESS / 2, z=BACK_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(base, rib)

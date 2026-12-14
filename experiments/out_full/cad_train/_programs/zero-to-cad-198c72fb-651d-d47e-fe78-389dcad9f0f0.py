import sand3d as s3d

HEX_SIDE = 40.0
BLOCK_THICKNESS = 20.0
CHAMFER = 2.0
PENTAGON_SIDE = 8.0
SPACING = 35.0
POCKET_W = 20.0
POCKET_H = 10.0
POCKET_DEPTH = 4.0
SIDE_POCKET_W = 15.0
SIDE_POCKET_H = 8.0
SIDE_POCKET_DEPTH = 5.0
HOLE_DIAMETER = 6.0

block = s3d.extrude("block", s3d.polygon(6, HEX_SIDE), BLOCK_THICKNESS)
s3d.chamfer(block, CHAMFER)
s3d.hole(block, HOLE_DIAMETER)
apothem = HEX_SIDE * 0.866 / 2
front = s3d.box("front pocket tool", POCKET_DEPTH + CHAMFER, POCKET_W, POCKET_H)
front = s3d.at(front, y=apothem - POCKET_DEPTH / 2 + CHAMFER / 2, z=(BLOCK_THICKNESS - POCKET_H) / 2, rz=90)
s3d.cut(block, front)
side = s3d.box("side pocket tool", SIDE_POCKET_DEPTH + CHAMFER, SIDE_POCKET_W, SIDE_POCKET_H)
side = s3d.at(side, x=(apothem - SIDE_POCKET_DEPTH / 2 + CHAMFER / 2) * 0.866, y=(apothem - SIDE_POCKET_DEPTH / 2 + CHAMFER / 2) * 0.5, z=(BLOCK_THICKNESS - SIDE_POCKET_H) / 2, rz=30)
s3d.cut(block, side)
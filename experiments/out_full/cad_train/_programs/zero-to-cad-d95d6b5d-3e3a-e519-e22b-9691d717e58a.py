import sand3d as s3d

OUTER_DIAMETER = 60.0
CORE_HEIGHT = 30.0
SHELL_THICKNESS = 4.0
TOP_BEVEL = 2.0
SLIDE_CLEARANCE = 1.5
BORE_DIAMETER = 20.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 15.0
FILLET_RADIUS = 1.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 4.0
POCKET_DEPTH = 5.0
EXTERNAL_BLOCK_WIDTH = 12.0
EXTERNAL_BLOCK_HEIGHT = 6.0
EXTERNAL_BLOCK_THICKNESS = 4.0

plate = s3d.cylinder("Part", OUTER_DIAMETER, SHELL_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_OFFSET * 2))
pockets = s3d.extrude("underside pockets", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH)
pockets = s3d.at(pockets, z=0).transform if False else pockets
pockets = s3d.at(pockets, x=-HOLE_OFFSET / 2, z=0)
pocket_pair = s3d.at(s3d.extrude("pocket", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH), on=s3d.grid(2, 1, HOLE_OFFSET))
s3d.cut(plate, pocket_pair)
block = s3d.box("Reinforcement", EXTERNAL_BLOCK_WIDTH, EXTERNAL_BLOCK_HEIGHT, EXTERNAL_BLOCK_THICKNESS)
block = s3d.at(block, z=SHELL_THICKNESS)
s3d.join(plate, block)
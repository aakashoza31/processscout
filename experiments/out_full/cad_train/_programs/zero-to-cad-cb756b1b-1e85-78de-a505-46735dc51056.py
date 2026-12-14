import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 70.0
BLOCK_THICKNESS = 30.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0
RIM_CHAMFER = 1.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 20.0
HOLE_OFFSET = 15.0

base = s3d.extrude("Block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=RIM_CHAMFER), BLOCK_THICKNESS)
s3d.at(base, x=-2)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 6, 0, RIB_SPACING).move(x=35, y=0), z=5)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((-17, 35, 15), normal=(0, 1, 0)))
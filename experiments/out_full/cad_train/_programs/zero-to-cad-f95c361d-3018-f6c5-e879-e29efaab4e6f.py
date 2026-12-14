import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
HEX_FLAT_TO_FLAT = 20.0
HEX_DEPTH = 12.0
INSERT_DIAMETER = 6.2
INSERT_DEPTH = 15.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_DIST = 0.8
RIB_HEIGHT = 5.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.box("rib", BLOCK_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(1, 3, 0, RIB_SPACING).move(z=BLOCK_HEIGHT))
s3d.join(part, ribs)
hex_pocket = s3d.extrude("hex pocket tool", s3d.polygon(6, HEX_FLAT_TO_FLAT), HEX_DEPTH)
s3d.cut(part, s3d.at(hex_pocket, rz=90))
positions = s3d.grid(2, 1, BLOCK_LENGTH / 2)
s3d.hole(part, INSERT_DIAMETER, depth=INSERT_DEPTH, on=positions.move(z=BLOCK_HEIGHT + RIB_HEIGHT))
s3d.hole(part, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=positions.move(z=BLOCK_HEIGHT + RIB_HEIGHT), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(part, CHAMFER_DIST, edges="top")
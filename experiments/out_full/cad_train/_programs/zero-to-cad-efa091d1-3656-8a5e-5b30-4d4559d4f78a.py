import sand3d as s3d

BLOCK_SIZE = 80.0
BLOCK_HEIGHT = 20.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 15.0
STAR_OUTER_RADIUS = 20.0
STAR_INNER_RADIUS = 9.0
STAR_POINTS = 5
CHAMFER_SIZE = 1.0

block = s3d.extrude("block", s3d.rect(BLOCK_SIZE, BLOCK_SIZE, chamfer=CHAMFER_SIZE), BLOCK_HEIGHT)
# Alternating outer and inner vertices of the centered five-point star.
star_outline = s3d.poly([(20, 0), (7.28, 5.29), (6.18, 19.02), (-2.78, 8.56), (-16.18, 11.76), (-9, 0), (-16.18, -11.76), (-2.78, -8.56), (6.18, -19.02), (7.28, -5.29)])
star_cutter = s3d.extrude("star_cutter", star_outline, BLOCK_HEIGHT * 3)
s3d.cut(block, s3d.at(star_cutter, z=-BLOCK_HEIGHT))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, BLOCK_SIZE - RIB_WIDTH, BLOCK_SIZE - RIB_WIDTH), z=BLOCK_HEIGHT)
s3d.join(block, ribs)

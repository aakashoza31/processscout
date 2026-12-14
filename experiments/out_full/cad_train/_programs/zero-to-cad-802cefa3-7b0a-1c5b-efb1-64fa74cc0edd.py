import sand3d as s3d

BLOCK_LENGTH = 80
BLOCK_WIDTH = 60
BLOCK_THICKNESS = 5
RIB_HEIGHT = 2
RIB_OFFSET = 4
HEX_FLAT_TO_FLAT = 12
HEX_DEPTH = 3
CHAMFER_DIST = 0.8
HOLE_DIAMETER = 4
HOLE_SPACING = 20

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DIST), BLOCK_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(BLOCK_LENGTH - 2 * RIB_OFFSET, BLOCK_WIDTH - 2 * RIB_OFFSET, chamfer=CHAMFER_DIST), RIB_HEIGHT)
s3d.at(rib, z=BLOCK_THICKNESS)
s3d.join(base, rib)
hex_radius = HEX_FLAT_TO_FLAT / 3**0.5
hex_circumradius = hex_radius / 2
pocket = s3d.extrude("hex pocket", s3d.polygon(6, 2 * hex_circumradius), HEX_DEPTH + BLOCK_THICKNESS)
s3d.at(pocket, z=BLOCK_THICKNESS + RIB_HEIGHT - HEX_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, depth=BLOCK_THICKNESS + RIB_HEIGHT, on=s3d.grid(2, 1, HOLE_SPACING))
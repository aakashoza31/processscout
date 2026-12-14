import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
BOSS_DIAMETER = 20.0
HEX_FLAT = 20.0
HEX_DEPTH = 10.0
SHOULDER_RADIUS = 5.0
SHOULDER_HEIGHT = 10.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 15.0

block = s3d.extrude("Part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=SHOULDER_RADIUS), BLOCK_HEIGHT)
s3d.hole(block, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET))
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(block, rib)
hex_pocket = s3d.extrude("Hex pocket tool", s3d.polygon(6, HEX_FLAT), HEX_DEPTH)
hex_pocket = s3d.at(hex_pocket, y=-BLOCK_WIDTH / 2 + HEX_DEPTH, z=BLOCK_HEIGHT - HEX_DEPTH / 2, rx=90)
s3d.cut(block, hex_pocket)
s3d.chamfer(block, CHAMFER_DIST, angle=30)
import sand3d as s3d

BLK_LEN = 80
BLK_WIDTH = 50
BLK_HEIGHT = 25
WALL_THICKNESS = 5
BOSS_DIA = 20
BOSS_DEPTH = 12
HEX_FLAT = 12
FILLET_RADIUS = 4
CHAMFER_DIST = 1
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_SPACING = 40
RIB_WIDTH = 8
RIB_LENGTH = 30
RIB_HEIGHT = 6

part = s3d.extrude("Part", s3d.rect(BLK_LEN, BLK_WIDTH, r=FILLET_RADIUS), BLK_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=BLK_HEIGHT)
s3d.join(part, rib)
boss_center_x = BLK_LEN / 2 - WALL_THICKNESS - BOSS_DEPTH / 2
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.hole(part, BOSS_DIA, on=(boss_center_x, 0))
s3d.chamfer(part, CHAMFER_DIST)

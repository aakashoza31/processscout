import sand3d as s3d

BLOCK_SIZE = 80.0
BLOCK_THICKNESS = 5.0
RIB_WIDTH = 30.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 45.0
HOLE_OFFSET = 15.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
SIDE_RIB_THICKNESS = 3.0
SIDE_RIB_HEIGHT = 4.0

base = s3d.box("Base", BLOCK_SIZE, BLOCK_SIZE, BLOCK_THICKNESS)
rib = s3d.extrude("CentralRib", s3d.rect(RIB_WIDTH, RIB_LENGTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
rib = s3d.at(rib, z=BLOCK_THICKNESS)
s3d.join(base, rib)
mid = BLOCK_SIZE / 2 - SIDE_RIB_THICKNESS / 2
side_y = s3d.at(s3d.box("SideRibY", SIDE_RIB_THICKNESS, BLOCK_SIZE, SIDE_RIB_HEIGHT), y=mid, z=BLOCK_THICKNESS)
side_x = s3d.at(s3d.box("SideRibX", BLOCK_SIZE, SIDE_RIB_THICKNESS, SIDE_RIB_HEIGHT), x=mid, z=BLOCK_THICKNESS)
s3d.join(base, side_y, side_x)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, x=BLOCK_SIZE / 2, z=BLOCK_THICKNESS / 2, ry=90)
s3d.join(base, boss)
dx = BLOCK_SIZE / 2 - HOLE_OFFSET
s3d.hole(base, HOLE_DIAMETER, depth=BLOCK_THICKNESS + RIB_HEIGHT + SIDE_RIB_HEIGHT + BOSS_RADIUS, on=s3d.grid(2, 2, dx * 2, dx * 2))
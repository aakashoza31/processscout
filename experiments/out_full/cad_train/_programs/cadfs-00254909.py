import sand3d as s3d

BLOCK_WIDTH = 100
BLOCK_DEPTH = 100
BLOCK_HEIGHT = 100
BOSS_RADIUS = 35
BOSS_LENGTH = 70
HOLE_DIAMETER = 5

part = s3d.at(s3d.box("Part", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT), x=-35, z=70)
vertical_boss = s3d.at(s3d.cylinder("Vertical boss", 2 * BOSS_RADIUS, BOSS_LENGTH), x=-35, y=0, z=0)
side_boss = s3d.at(s3d.cylinder("Side boss", 2 * BOSS_RADIUS, BOSS_LENGTH), x=15, y=0, z=120, ry=90)
s3d.join(part, vertical_boss, side_boss)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((15.88, -35, 120.42), normal=(0, 1, 0)))
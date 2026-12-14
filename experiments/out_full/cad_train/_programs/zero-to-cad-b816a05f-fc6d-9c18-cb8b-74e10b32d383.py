import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
WALL_THICKNESS = 4.0
OUTER_RADIUS = 17.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
MID_X = (OUTER_RADIUS + INNER_RADIUS) / 2.0
ARC_RADIUS = (OUTER_RADIUS - INNER_RADIUS) / 2.0
BOSS_DIAMETER = 14.0
BOSS_HEIGHT = 20.0
TAPPED_HOLE_DIAMETER = 5.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0

jaw = s3d.tube("jaw shell", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, OUTER_RADIUS)
clip = s3d.box("length clip", JAW_LENGTH, 2 * OUTER_RADIUS, 2 * OUTER_RADIUS)
clip = s3d.at(clip, z=-OUTER_RADIUS)
s3d.intersect(jaw, clip)

boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, x=0, z=0, ry=90)
s3d.join(jaw, boss)

bore = s3d.cylinder("tapped bore", TAPPED_HOLE_DIAMETER, BOSS_HEIGHT + 2)
bore = s3d.at(bore, x=0, z=0, ry=90)
s3d.cut(jaw, bore)

slot_tool = s3d.box("slot tool", SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS, SLOT_DEPTH)
slot_tool = s3d.at(slot_tool, y=OUTER_RADIUS - SLOT_DEPTH / 2, z=0)
s3d.cut(jaw, slot_tool)

rib = s3d.box("rib", JAW_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT / 2)
s3d.join(jaw, rib)

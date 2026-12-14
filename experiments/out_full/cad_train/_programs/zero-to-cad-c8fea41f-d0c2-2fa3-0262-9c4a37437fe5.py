import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 60.0
BRACKET_THICKNESS = 8.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 50.0
HOLE_SPACING_Y = 40.0
BOSS_OUTER_RADIUS = 30.0
BOSS_HEIGHT = 20.0
BOSS_WALL_THICKNESS = 2.0
SPLIT_GAP = 1.0
CHAMFER_DIST = 1.0
BOTTOM_RIB_HEIGHT = 4.0
BOTTOM_RIB_THICKNESS = 2.0

boss_base_z = BRACKET_THICKNESS + RIB_HEIGHT
plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib = s3d.at(s3d.box("CentralRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=BRACKET_THICKNESS)
s3d.chamfer(rib, CHAMFER_DIST, edges="top", angle=30.0)
bottom_rib = s3d.box("BottomRib", BRACKET_LENGTH, BOTTOM_RIB_THICKNESS, BOTTOM_RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_OUTER_RADIUS * 2, BOSS_HEIGHT), z=boss_base_z)
cavity = s3d.at(s3d.cylinder("Cavity", (BOSS_OUTER_RADIUS - BOSS_WALL_THICKNESS) * 2, BOSS_HEIGHT - BOSS_WALL_THICKNESS * 2), z=boss_base_z + BOSS_WALL_THICKNESS)
s3d.cut(boss, cavity)
s3d.join(plate, rib, bottom_rib, boss)
split = s3d.at(s3d.box("Split", SPLIT_GAP, BOSS_HEIGHT + 2, BOSS_OUTER_RADIUS * 2 + 2), z=boss_base_z - (BOSS_HEIGHT + 2) / 2)
s3d.cut(plate, split)
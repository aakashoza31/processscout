import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
TOTAL_THICKNESS = 8.0
WALL_THICKNESS = 1.2
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 5.0
BOSS_HOLE_DIAMETER = 2.5
BOSS_CBORE_DIAMETER = 5.0
BOSS_CBORE_DEPTH = 2.0
GROOVE_WIDTH = 1.0
GROOVE_DEPTH = 1.5
CHAMFER_SIZE = 0.4
BOSS_COUNT = 3
BOSS_ANGLE_OFFSET = 15.0

base = s3d.cylinder("Base", OUTER_RADIUS * 2, TOTAL_THICKNESS)
cavity = s3d.cylinder("Cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, TOTAL_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)

boss_height_straight = BOSS_HEIGHT - CHAMFER_SIZE
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, boss_height_straight)
rim = s3d.cone("Boss chamfer", BOSS_RADIUS * 2, CHAMFER_SIZE, d2=2 * (BOSS_RADIUS - CHAMFER_SIZE))
rim = s3d.at(rim, z=boss_height_straight)
s3d.join(boss, rim)
bosses = s3d.at(boss, on=s3d.ring(BOSS_COUNT, INNER_RADIUS + WALL_THICKNESS / 2, start=BOSS_ANGLE_OFFSET), z=TOTAL_THICKNESS)
s3d.join(base, bosses)
s3d.hole(base, BOSS_HOLE_DIAMETER, on=s3d.ring(BOSS_COUNT, INNER_RADIUS + WALL_THICKNESS / 2, start=BOSS_ANGLE_OFFSET), cbore=(BOSS_CBORE_DIAMETER, BOSS_CBORE_DEPTH))

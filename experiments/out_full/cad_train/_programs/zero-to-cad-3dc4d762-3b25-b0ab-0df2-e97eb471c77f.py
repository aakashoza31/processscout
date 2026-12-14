import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
HOUSING_HEIGHT = 60.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 15.0
THREAD_DEPTH = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 8.0
POCKET_WIDTH = 12.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0

housing = s3d.cylinder("housing", 2 * OUTER_RADIUS, HOUSING_HEIGHT)
cavity_depth = HOUSING_HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, cavity_depth), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
groove = s3d.at(s3d.cylinder("groove", 2 * (OUTER_RADIUS - GROOVE_DEPTH), GROOVE_WIDTH), y=HOUSING_HEIGHT / 2 - GROOVE_WIDTH / 2)
s3d.cut(housing, groove)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HOUSING_HEIGHT)
s3d.join(housing, boss)
thread_cut = s3d.at(s3d.cylinder("thread_cut", 2 * (BOSS_RADIUS - THREAD_DEPTH), BOSS_HEIGHT), z=HOUSING_HEIGHT)
s3d.cut(housing, thread_cut)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.Frame((OUTER_RADIUS - MOUNT_HOLE_OFFSET, 0, 0), normal=(1, 0, 0)), depth=2 * OUTER_RADIUS)
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), y=HOUSING_HEIGHT / 2 - POCKET_LENGTH / 2, z=INNER_RADIUS)
s3d.cut(housing, pocket)
import sand3d as s3d

OUTER_DIA = 40.0
THICKNESS = 8.0
WALL_THK = 2.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 6.0
HOLE_DIA = 4.0
COUNTERSINK_ANGLE = 45.0
NUM_HOLES = 6
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.5

RADIUS = OUTER_DIA / 2 - WALL_THK - 4.0
HOLE_DEPTH = THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_DIST

base = s3d.cylinder("Spacer", OUTER_DIA, THICKNESS)
cavity = s3d.at(s3d.cylinder("Shell cavity", OUTER_DIA - 2 * WALL_THK, THICKNESS - 2 * WALL_THK), z=WALL_THK)
s3d.cut(base, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=THICKNESS)
s3d.fillet(boss, FILLET_RADIUS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.ring(NUM_HOLES, RADIUS).move(z=THICKNESS + BOSS_HEIGHT))
s3d.chamfer(base, CHAMFER_DIST, edges="bottom", angle=30)
base = s3d.transform(base, x=-0.0244)
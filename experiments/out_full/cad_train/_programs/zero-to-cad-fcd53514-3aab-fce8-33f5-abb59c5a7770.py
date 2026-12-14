import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
RING_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
NUM_HOLES = 6
HOLE_PATTERN_RADIUS = 20.0
BOSS_WIDTH = 12.0
BOSS_DEPTH = 8.0
BOSS_HEIGHT = 4.0
CHAMFER_SIZE = 0.5

body = s3d.cylinder("body", OUTER_DIAMETER, RING_HEIGHT)
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, RING_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.box("boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT)
boss = s3d.at(boss, z=RING_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER, depth=RING_HEIGHT + BOSS_HEIGHT + 2 * WALL_THICKNESS, on=s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
import sand3d as s3d

OUTER_DIAMETER = 80
HEIGHT = 30
WALL_THICKNESS = 3
BOSS_DIAMETER = 30
BOSS_HEIGHT = 12
CHAMFER_SIZE = 1
RECESS_DEPTH = 4
RECESS_EXTRA_RADIUS = 6
RIB_WIDTH = 5
RIB_HEIGHT = 3
RIB_THICKNESS = WALL_THICKNESS / 2
NUM_RIBS = 6

body = s3d.cylinder("cap", OUTER_DIAMETER, HEIGHT - CHAMFER_SIZE)
top = s3d.at(s3d.cone("outer bevel", OUTER_DIAMETER, CHAMFER_SIZE, d2=OUTER_DIAMETER - 2 * CHAMFER_SIZE), z=HEIGHT - CHAMFER_SIZE)
s3d.join(body, top)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - CHAMFER_SIZE - BOSS_HEIGHT), z=BOSS_HEIGHT)
s3d.cut(body, cavity)
inner_bevel = s3d.at(s3d.cone("inner bevel", OUTER_DIAMETER - 2 * WALL_THICKNESS, CHAMFER_SIZE, d2=OUTER_DIAMETER - 2 * WALL_THICKNESS + 2 * CHAMFER_SIZE), z=HEIGHT - CHAMFER_SIZE)
s3d.cut(body, inner_bevel)
recess = s3d.tube("recess", BOSS_DIAMETER + 2 * RECESS_EXTRA_RADIUS, BOSS_DIAMETER, RECESS_DEPTH)
s3d.cut(body, recess)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), on=s3d.ring(NUM_RIBS, OUTER_DIAMETER / 2 - RIB_THICKNESS / 2), z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(body, ribs)
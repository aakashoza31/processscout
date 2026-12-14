import sand3d as s3d

OUTER_RADIUS = 40.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 0.8
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
NUM_HOLES = 6
HOLE_CIRCLE_RADIUS = 25.0
RIB_COUNT = 8
RIB_WIDTH = 3.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0

body = s3d.cylinder("body", 2 * OUTER_RADIUS, HEIGHT)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HEIGHT)
s3d.join(body, boss)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_THICKNESS / 2), z=HEIGHT / 2 + RIB_HEIGHT / 2)
s3d.join(body, ribs)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_CIRCLE_RADIUS).move(z=HEIGHT))
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
import sand3d as s3d
import math

FLANGE_RADIUS = 20.0
FLANGE_HALF_HEIGHT = 15.0
FLANGE_THICKNESS = 10.0
CORNER_RADIUS = 2.0
EDGE_RADIUS = 0.5
BOLT_CIRCLE_RADIUS = 16.0
BOLT_HOLE_RADIUS = 2.25
BOLT_COUNT = 6
BOSS_RADIUS = 12.0
BORE_RADIUS = 6.0
BOSS_HEIGHT = 30.0

END_X = math.sqrt(FLANGE_RADIUS**2 - FLANGE_HALF_HEIGHT**2)
flange = s3d.extrude("flange", s3d.circle(2 * FLANGE_RADIUS), FLANGE_THICKNESS)
clip = s3d.box("profile clip", 2 * FLANGE_RADIUS, 2 * FLANGE_HALF_HEIGHT, FLANGE_THICKNESS)
flange = s3d.intersect(flange, clip)
s3d.hole(flange, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_THICKNESS)
flange = s3d.join(flange, boss)
s3d.hole(flange, 2 * BORE_RADIUS)
s3d.chamfer(flange, EDGE_RADIUS, edges="all", angle=30)
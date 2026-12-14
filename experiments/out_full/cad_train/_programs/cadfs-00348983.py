import sand3d as s3d
import math

BASE_RADIUS = 25.0
BASE_DEPTH = 10.0
BOSS_RADIUS = 6.5
BOSS_HEIGHT = 7.0
FLANGE_RADIUS = 12.5
FLANGE_HEIGHT = 2.0
CENTER_HOLE_RADIUS = 4.0
POCKET_RADIUS = 21.0
POCKET_DEPTH = 8.5
BOLT_CIRCLE_RADIUS = 8.0
HOLE_RADIUS = 1.65
SMALL_HOLE_RADIUS = 1.2
HOLE_DEPTH = 4.25
EDGE_ROUND = 0.3

base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_DEPTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_HEIGHT), z=BASE_DEPTH + BOSS_HEIGHT)
part = s3d.join(base, boss, flange)
s3d.hole(part, CENTER_HOLE_RADIUS * 2, depth=None)
s3d.pocket(part, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=part.face("bottom"))
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(2, BOLT_CIRCLE_RADIUS).move(z=BASE_DEPTH + BOSS_HEIGHT + FLANGE_HEIGHT))
s3d.hole(part, SMALL_HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.ring(2, BOLT_CIRCLE_RADIUS, start=90).move(z=BASE_DEPTH + BOSS_HEIGHT + FLANGE_HEIGHT))
s3d.fillet(part, EDGE_ROUND, edges="all")
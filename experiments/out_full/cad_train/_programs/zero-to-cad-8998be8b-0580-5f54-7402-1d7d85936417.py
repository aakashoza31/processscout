import sand3d as s3d
import math

OUTER_RADIUS = 40.0
BASE_THICKNESS = 5.0
RIM_RADIUS = 30.0
RIM_HEIGHT = 3.0
HOLE_DIAMETER = 8.5
HOLE_RADIUS_OFFSET = 12.0
BEVEL_ANGLE = 30.0
BOTTOM_POCKET_WIDTH = 20.0
BOTTOM_POCKET_DEPTH = 2.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 2.5

bevel_distance = BASE_THICKNESS * math.tan(math.radians(BEVEL_ANGLE))
flange = s3d.cylinder("flange", 2 * OUTER_RADIUS, BASE_THICKNESS)
rim = s3d.at(s3d.cylinder("rim", 2 * RIM_RADIUS, RIM_HEIGHT), z=BASE_THICKNESS)
s3d.join(flange, rim)
pocket_profile = s3d.rect(BOTTOM_POCKET_WIDTH, BOTTOM_POCKET_WIDTH, chamfer=bevel_distance)
s3d.pocket(flange, pocket_profile, depth=BOTTOM_POCKET_DEPTH, on=flange.face("bottom"))
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(2, HOLE_RADIUS_OFFSET))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS + RIM_HEIGHT)
s3d.join(flange, boss)
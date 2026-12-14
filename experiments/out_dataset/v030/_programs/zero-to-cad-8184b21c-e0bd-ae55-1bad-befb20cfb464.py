import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 30.0
KNOB_TOP_RADIUS = 20.0
KNOB_HEIGHT = 45.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 6.0
KNURL_TOOTH_RADIUS = 2.0
KNURL_TOOTH_HEIGHT = 3.0
KNURL_COUNT = 12
CHAMFER_DIST = 0.8

knob = s3d.extrude("knob", s3d.circle(KNOB_OUTER_RADIUS * 2), KNOB_HEIGHT, taper=math.degrees(math.atan((KNOB_OUTER_RADIUS - KNOB_TOP_RADIUS) / KNOB_HEIGHT)))
teeth = s3d.at(s3d.cylinder("knurl tooth", KNURL_TOOTH_RADIUS * 2, KNURL_TOOTH_HEIGHT), on=s3d.ring(KNURL_COUNT, KNOB_OUTER_RADIUS - KNURL_TOOTH_RADIUS * 3.0), z=KNOB_HEIGHT / 2)
s3d.join(knob, teeth)
boss_straight = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT - CHAMFER_DIST), z=KNOB_HEIGHT)
boss_top = s3d.at(s3d.cone("boss chamfer", BOSS_RADIUS * 2, CHAMFER_DIST, d2=(BOSS_RADIUS - CHAMFER_DIST) * 2), z=KNOB_HEIGHT + BOSS_HEIGHT - CHAMFER_DIST)
s3d.join(knob, boss_straight, boss_top)
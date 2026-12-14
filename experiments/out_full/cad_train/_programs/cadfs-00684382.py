import sand3d as s3d

OUTER_DIAMETER = 50.8
INNER_RADIUS = 22.225
HEIGHT = 25.4
BOTTOM_THICKNESS = 3.175
HOLE_DIAMETER = 5

cup = s3d.extrude("cup", s3d.circle(OUTER_DIAMETER), HEIGHT)
s3d.pocket(cup, s3d.circle(2 * INNER_RADIUS), depth=HEIGHT - BOTTOM_THICKNESS, on=cup.face("top"))
s3d.hole(cup, HOLE_DIAMETER)
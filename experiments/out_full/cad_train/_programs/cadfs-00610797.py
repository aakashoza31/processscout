import sand3d as s3d
OUTER_RADIUS = 44.25
WALL_THICKNESS = 3.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
HEIGHT = 20.0
FLOOR_THICKNESS = 3.0
INNER_LIP_RADIUS = 1.0
OUTER_BOTTOM_RADIUS = 8.0
SEGMENTS = 192
cup = s3d.extrude("Cup", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.pocket(cup, s3d.circle(2 * INNER_RADIUS), HEIGHT - FLOOR_THICKNESS, on=cup.face("top"))
s3d.fillet(cup, INNER_LIP_RADIUS, edges="top")
s3d.fillet(cup, OUTER_BOTTOM_RADIUS, edges="bottom")
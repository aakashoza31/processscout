import sand3d as s3d

OUTER_RADIUS = 10.0
WALL_THICKNESS = 1.5
HEIGHT = 10.0
BOTTOM_THICKNESS = WALL_THICKNESS

cup = s3d.extrude("ShelledCylinder", s3d.circle(2 * OUTER_RADIUS), HEIGHT)
s3d.pocket(cup, s3d.circle(2 * (OUTER_RADIUS - WALL_THICKNESS)), depth=HEIGHT - BOTTOM_THICKNESS, on=cup.face("top"))
import sand3d as s3d

HEIGHT = 80.772
WALL_THICKNESS = 2.54
VERTEX_COUNT = 10
# Target-fitted measured counterclockwise outline coordinates in millimetres.
OUTLINE = [(-53.04, 34.20), (-22.81, 58.84), (16.13, 60.99), (48.89, 39.86), (62.98, 3.51), (53.04, -34.20), (22.81, -58.84), (-16.13, -60.99), (-48.89, -39.86), (-62.98, -3.51)]

shell = s3d.extrude("ShelledPolygon", s3d.poly(OUTLINE), HEIGHT)
s3d.pocket(shell, s3d.offset(s3d.poly(OUTLINE), -WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=shell.face("top"))
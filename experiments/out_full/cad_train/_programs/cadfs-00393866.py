import sand3d as s3d

LEFT_X = 0.0
RIGHT_X = 14.39
BOTTOM_Y = -68.21
TOP_Y = 40.87
CORNER_RADIUS = 6.35
EXTRUSION_DEPTH = 94.996

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y
profile = s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS)
shape = s3d.extrude("RoundedProfile", profile, EXTRUSION_DEPTH)
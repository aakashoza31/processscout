import sand3d as s3d

LEFT_TOP_X = -38.41
RIGHT_TOP_X = 44.99
RIGHT_BOTTOM_X = 47.99
LEFT_BOTTOM_X = -21.85
TOP_Y = 38.81
BOTTOM_Y = -19.05
CIRCLE_RADIUS = 15.64
OFFSET = 25.4
DEPTH = 152.4

outline = s3d.poly([
    (LEFT_TOP_X, TOP_Y),
    (RIGHT_TOP_X, TOP_Y),
    (RIGHT_BOTTOM_X, BOTTOM_Y),
    (LEFT_BOTTOM_X, BOTTOM_Y),
])
shape = s3d.extrude("Extruded sketch", outline, DEPTH)
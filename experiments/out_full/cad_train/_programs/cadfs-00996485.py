import sand3d as s3d

LEFT_X = -45.22
RIGHT_X = 44.78
TIP_X = LEFT_X - 10
TOP_Y = 0
BOTTOM_Y = -5
TIP_Y = -2.78
EXTRUSION_DEPTH = 50

CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = (TOP_Y + BOTTOM_Y) / 2
profile = s3d.poly([
    (LEFT_X - CENTER_X, TOP_Y - CENTER_Y),
    (RIGHT_X - CENTER_X, TOP_Y - CENTER_Y),
    (RIGHT_X - CENTER_X, BOTTOM_Y - CENTER_Y),
    (LEFT_X - CENTER_X, BOTTOM_Y - CENTER_Y),
    (TIP_X - CENTER_X, TIP_Y - CENTER_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
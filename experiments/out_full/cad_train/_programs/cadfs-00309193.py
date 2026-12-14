import sand3d as s3d

LEFT_X = -1499.32
RIGHT_X = 4320.68
TOP_LEFT_Y = 287.89
TOP_RIGHT_Y = 289.41
BOTTOM_LEFT_Y = -210.59
BOTTOM_RIGHT_Y = -210.59
EXTRUSION_DEPTH = 800

profile = s3d.poly([
    (LEFT_X, TOP_LEFT_Y),
    (RIGHT_X, TOP_RIGHT_Y),
    (RIGHT_X, BOTTOM_RIGHT_Y),
    (LEFT_X, BOTTOM_LEFT_Y),
    s3d.arc(center=(LEFT_X, (TOP_LEFT_Y + BOTTOM_LEFT_Y) / 2), r=(TOP_LEFT_Y - BOTTOM_LEFT_Y) / 2, start=270, end=90),
])
shape = s3d.extrude("ExtrudedRoundedProfile", profile, EXTRUSION_DEPTH)
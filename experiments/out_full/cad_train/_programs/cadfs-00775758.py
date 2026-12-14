import sand3d as s3d

LEFT = -51.09
RIGHT = 106.85
BOTTOM = 0.0
RIGHT_TOP = 72.85
LEFT_TOP = 151.19
OFFSET = 25.4
DEPTH = 304.8

profile = s3d.poly([
    (LEFT - (LEFT + RIGHT) / 2, BOTTOM - LEFT_TOP / 2),
    (RIGHT - (LEFT + RIGHT) / 2, BOTTOM - LEFT_TOP / 2),
    (RIGHT - (LEFT + RIGHT) / 2, RIGHT_TOP - LEFT_TOP / 2),
    (LEFT - (LEFT + RIGHT) / 2, LEFT_TOP - LEFT_TOP / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
import sand3d as s3d

BOTTOM_Y = -26.03
TOP_Y = -114.93
BOTTOM_LEFT_X = -609.42
BOTTOM_RIGHT_X = 609.78
TOP_LEFT_X = -668.33
TOP_RIGHT_X = 564.48
EXTRUDE_DEPTH = 38.1

profile = s3d.poly([
    (BOTTOM_LEFT_X, BOTTOM_Y),
    (BOTTOM_RIGHT_X, BOTTOM_Y),
    (TOP_RIGHT_X, TOP_Y),
    (TOP_LEFT_X, TOP_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH)
s3d.at(part, x=(BOTTOM_LEFT_X + BOTTOM_RIGHT_X + TOP_LEFT_X + TOP_RIGHT_X) / -4, y=(BOTTOM_Y + TOP_Y) / -2)
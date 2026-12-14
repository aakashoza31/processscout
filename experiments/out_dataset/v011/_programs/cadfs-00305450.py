import sand3d as s3d

BOTTOM_WIDTH = 152.4
TOP_WIDTH = 25.4
Y_BOTTOM = -96.37
Y_SHOULDER = 30.6
Y_TOP = 132.23
THICKNESS = 12.7

profile = s3d.poly([
    (-BOTTOM_WIDTH / 2, Y_BOTTOM),
    (BOTTOM_WIDTH / 2, Y_BOTTOM),
    (BOTTOM_WIDTH / 2, Y_SHOULDER),
    (TOP_WIDTH / 2, Y_TOP),
    (-TOP_WIDTH / 2, Y_TOP),
    (-BOTTOM_WIDTH / 2, Y_SHOULDER),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)
s3d.at(part, y=-(Y_BOTTOM + Y_TOP) / 2)
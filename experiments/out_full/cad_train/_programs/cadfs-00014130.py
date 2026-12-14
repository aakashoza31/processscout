import sand3d as s3d

TOP_Y = 50.69
BOTTOM_Y = -54.31
RIGHT_X = 0.0
TOP_LEFT_X = -8.6
BOTTOM_LEFT_X = -8.6
DEPTH = 2.0
TOP_ARC_MID_X = -4.3
BOTTOM_ARC_MID_X = -4.3
TOP_RADIUS = 4.3
BOTTOM_RADIUS = 4.3

profile = s3d.poly([
    s3d.arc(center=(TOP_ARC_MID_X, TOP_Y), r=TOP_RADIUS, start=0, end=180),
    (BOTTOM_LEFT_X, BOTTOM_Y),
    s3d.arc(center=(BOTTOM_ARC_MID_X, BOTTOM_Y), r=BOTTOM_RADIUS, start=180, end=360),
    (RIGHT_X, TOP_Y),
])
part = s3d.extrude("Extruded_Profile", profile, DEPTH)
s3d.at(part, x=-4.3, y=-1.67)

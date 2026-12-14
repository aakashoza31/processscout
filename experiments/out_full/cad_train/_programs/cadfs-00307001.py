import sand3d as s3d

TOP_X = -2.0
TOP_Y = -2.0
LEFT_X = -56.0
RIGHT_BOTTOM_Y = -12.0
THICKNESS = 0.1

profile = s3d.poly([
    (TOP_X, TOP_Y),
    (LEFT_X, TOP_Y),
    s3d.arc(center=(-58.6, -9.0), r=8.3, start=109, end=253),
    s3d.arc(center=(-58.6, -17.5), r=9.2, start=163, end=324),
    s3d.arc(center=(-57.5, -32.5), r=8.5, start=330, end=428),
    s3d.arc(center=(-40.0, -31.0), r=15.8, start=240, end=284),
    s3d.arc(center=(-22.5, -32.0), r=13.8, start=105, end=310),
    s3d.arc(center=(-5.0, -18.0), r=13.0, start=163, end=194),
    (TOP_X, RIGHT_BOTTOM_Y),
])
part = s3d.extrude("ProfileExtrusion", profile, THICKNESS)
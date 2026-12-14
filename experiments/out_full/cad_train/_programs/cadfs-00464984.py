import sand3d as s3d

AXIS_X = 281.686
OUTER_X = 0.0
INNER_LIP_X = 1.905
ARC_JOIN_X = 6.858
LOWER_Z = 0.0
ARC_END_Z = 8.382
BOTTOM_FACE_Z = 13.335
TOP_FACE_Z = 15.24

profile = s3d.poly([
    (AXIS_X - OUTER_X, LOWER_Z),
    (AXIS_X - OUTER_X, ARC_END_Z),
    s3d.arc(through=(AXIS_X - 2.01, 13.23), to=(AXIS_X - ARC_JOIN_X, TOP_FACE_Z)),
    (0, TOP_FACE_Z),
    (0, BOTTOM_FACE_Z),
    (AXIS_X - ARC_JOIN_X, BOTTOM_FACE_Z),
    (AXIS_X - INNER_LIP_X, ARC_END_Z),
    (AXIS_X - INNER_LIP_X, LOWER_Z),
])
part = s3d.revolve("RevolvedPart", profile)
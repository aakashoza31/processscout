import sand3d as s3d

AXIS_Y = 11.87
LEFT_X = -3.0
JOIN_X = 0.0
RIGHT_X = 5.0
INNER_LEFT_Y = 10.37
OUTER_LEFT_Y = 9.37
INNER_JOIN_Y = 6.37
OUTER_JOIN_Y = 5.37
INNER_RIGHT_Y = 2.87
OUTER_RIGHT_Y = 1.87

solid = s3d.revolve("RevolvedSolid", [
    (AXIS_Y - OUTER_LEFT_Y, LEFT_X - 1),
    (AXIS_Y - OUTER_JOIN_Y, JOIN_X - 1),
    (AXIS_Y - OUTER_RIGHT_Y, RIGHT_X - 1),
    (AXIS_Y - INNER_RIGHT_Y, RIGHT_X - 1),
    (AXIS_Y - INNER_JOIN_Y, JOIN_X - 1),
    (AXIS_Y - INNER_LEFT_Y, LEFT_X - 1),
])
solid = s3d.transform(solid, ry=90, z=AXIS_Y - OUTER_RIGHT_Y)
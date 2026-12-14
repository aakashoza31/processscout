import sand3d as s3d

LEFT_END_X = -46.21
LEFT_SHOULDER_X = -30.72
LEFT_INNER_X = -10.48
RIGHT_END_X = 5.02
CENTER_X = -20.6
AXIS_Y = -1.91
OUTER_TOP_Y = 23.59
STEP_Y = 10.0
ARC_LEFT_X = -29.38
ARC_LEFT_Y = 20.71
ARC_MID_X = -20.6
ARC_MID_Y = 14.89
ARC_RIGHT_X = -11.82
ARC_RIGHT_Y = 20.71

step_r = STEP_Y - AXIS_Y
outer_r = OUTER_TOP_Y - AXIS_Y
arc = s3d.spline([
    (ARC_LEFT_Y - AXIS_Y, ARC_LEFT_X - CENTER_X),
    (ARC_MID_Y - AXIS_Y, ARC_MID_X - CENTER_X),
    (ARC_RIGHT_Y - AXIS_Y, ARC_RIGHT_X - CENTER_X),
], tangents=((-0.92, 0.39), (0.92, 0.39)))
profile = s3d.poly([
    (0, LEFT_END_X - CENTER_X),
    (step_r, LEFT_END_X - CENTER_X),
    (step_r, LEFT_SHOULDER_X - CENTER_X),
    (outer_r, LEFT_SHOULDER_X - CENTER_X),
    (ARC_LEFT_Y - AXIS_Y, ARC_LEFT_X - CENTER_X),
    arc,
    (outer_r, LEFT_INNER_X - CENTER_X),
    (step_r, LEFT_INNER_X - CENTER_X),
    (step_r, RIGHT_END_X - CENTER_X),
    (0, RIGHT_END_X - CENTER_X),
])
part = s3d.revolve("RevolvedPart", profile)
part = s3d.transform(part, ry=90, z=OUTER_TOP_Y - AXIS_Y)
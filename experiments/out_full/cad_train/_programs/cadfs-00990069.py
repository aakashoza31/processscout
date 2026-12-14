import sand3d as s3d

TIP_X = 0.0
TIP_Y = -377.38
LEFT_X = -385.13
RIGHT_X = 214.12
AXIS_Y = 111.92
TIP_RADIUS = AXIS_Y - TIP_Y
INNER_RADIUS = AXIS_Y
CENTER_X = (LEFT_X + RIGHT_X) / 2

shape = s3d.revolve("RevolvedTriangle", [(TIP_RADIUS, TIP_X - CENTER_X), (INNER_RADIUS, LEFT_X - CENTER_X), (INNER_RADIUS, RIGHT_X - CENTER_X)])
shape = s3d.transform(shape, ry=90, z=TIP_RADIUS)
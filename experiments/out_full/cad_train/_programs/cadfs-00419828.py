import sand3d as s3d
OUTER_RADIUS = 12.7
HALF_THICKNESS = 1.27
INNER_SIDE_RADIUS = 12.192
START_DX = -1.52
START_DZ = -2.58
END_DX = 1.66
END_DZ = -2.5
curve = s3d.spline([(OUTER_RADIUS, HALF_THICKNESS), (INNER_SIDE_RADIUS, 0), (OUTER_RADIUS, -HALF_THICKNESS)], tangents=((START_DX, START_DZ), (END_DX, END_DZ)))
profile = s3d.poly([(0, HALF_THICKNESS), curve, (0, -HALF_THICKNESS)])
s3d.revolve("RevolvedSplineSolid", profile)
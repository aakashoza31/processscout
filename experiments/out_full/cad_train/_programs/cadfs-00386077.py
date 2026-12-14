import sand3d as s3d

AXIS_X = -67.97
Z_LIFT = 52.4663
# Fitted section coordinates (radial coordinate, axial coordinate), rounded to 0.01 mm.
E0 = [(0.00, 30.33), (13.41, 49.54), (37.80, 66.00), (47.25, 66.92), (48.47, 52.90), (39.63, 30.03), (11.89, 5.03)]
E1 = [(11.89, 5.03), (29.27, -9.29), (46.03, -30.32), (52.74, -51.05), (25.91, -48.00), (0.00, -33.68)]
# Fitted start and end tangent directions of the two profile splines, in section units.
E0_START = (64.75, 116.41)
E0_END = (-9.42, 5.43)
E1_START = (95.00, -72.22)
E1_END = (-105.42, 70.79)
PROFILE = s3d.poly([s3d.spline([(x - AXIS_X, z + Z_LIFT) for x, z in E0], tangents=(E0_START, E0_END)), s3d.spline([(x - AXIS_X, z + Z_LIFT) for x, z in E1], tangents=(E1_START, E1_END))])
s3d.revolve("RevolvedSolid", PROFILE)
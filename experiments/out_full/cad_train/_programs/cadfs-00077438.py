import sand3d as s3d

SMALL_END_X = 0.0
TRANSITION_X = 25.0
LARGE_END_X = 80.0
TRANSITION_RADIUS = 2.35
LARGE_END_RADIUS = 5.0

part = s3d.at(s3d.revolve("RevolvedPart", [(0, 0), (0, 80), (5, 80), (2.35, 25), (2.35, 0)]), x=-40, z=5, ry=90)

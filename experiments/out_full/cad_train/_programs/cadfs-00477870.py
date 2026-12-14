import sand3d as s3d
LENGTH = 12.7
END_RADIUS = 25.4
WAIST_RADIUS = 18.47
BORE_DIAMETER = 6.35
part = s3d.revolve("RevolvedPart", [(BORE_DIAMETER / 2, 0), (END_RADIUS, 0), (WAIST_RADIUS, LENGTH / 2), (END_RADIUS, LENGTH), (BORE_DIAMETER / 2, LENGTH)])
part = s3d.transform(part, x=-LENGTH / 2, z=END_RADIUS, ry=90)

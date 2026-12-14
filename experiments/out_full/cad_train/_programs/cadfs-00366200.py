import sand3d as s3d

OUTER_RADIUS = 25.4
SHOULDER_RADIUS = 20.32
ARC_RADIUS = 5.08
HALF_LENGTH = 12.7
ARC_HALF_WIDTH = 5.08
BORE_RADIUS = 10.16 / 2

profile = s3d.poly([(BORE_RADIUS, -HALF_LENGTH), (OUTER_RADIUS, -HALF_LENGTH), (OUTER_RADIUS, -ARC_HALF_WIDTH), s3d.arc(center=(OUTER_RADIUS, 0), r=ARC_RADIUS, start=270, end=90), (OUTER_RADIUS, HALF_LENGTH), (BORE_RADIUS, HALF_LENGTH)])
part = s3d.revolve("Revolved_part", profile)
part = s3d.transform(part, ry=90, z=OUTER_RADIUS)
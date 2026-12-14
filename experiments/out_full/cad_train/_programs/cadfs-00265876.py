import sand3d as s3d

OUTER_RADIUS = 2.0
INNER_RADIUS = 1.3
STRAIGHT_LENGTH = 34.0
BEND_RADIUS = 16.0
END_LENGTH = 9.0
BEND_ANGLE = 90

profile = s3d.poly([s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=360), s3d.arc(center=(0, 0), r=INNER_RADIUS, start=360, end=0)])
path = s3d.spline([(0, 0, 0), (0, 0, STRAIGHT_LENGTH), (-BEND_RADIUS + BEND_RADIUS / 1.414, 0, STRAIGHT_LENGTH + BEND_RADIUS / 1.414), (-BEND_RADIUS, 0, STRAIGHT_LENGTH + BEND_RADIUS), (-BEND_RADIUS - END_LENGTH, 0, STRAIGHT_LENGTH + BEND_RADIUS)], tangents=((0, 0, 1), (-1, 0, 0)))
tube = s3d.sweep("SweptTube", profile, path)
s3d.transform(tube, z=OUTER_RADIUS)
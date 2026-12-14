import sand3d as s3d

MAJOR_RADIUS = 1632.15
TUBE_RADIUS = 19.43
START_ANGLE = 248
END_ANGLE = 292

path = s3d.arc(center=(0, 0), r=MAJOR_RADIUS, start=START_ANGLE, end=END_ANGLE)
tube = s3d.sweep("RevolvedTube", s3d.circle(2 * TUBE_RADIUS), path)
s3d.transform(tube, y=1582.0, z=TUBE_RADIUS)
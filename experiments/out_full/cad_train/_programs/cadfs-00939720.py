import sand3d as s3d

DIAMETER = 20
RADIUS = DIAMETER / 2
LOWER_EXTENSION = 10
EXTRUSION_DEPTH = 20
OFFSET_DISTANCE = 25
profile = s3d.poly([(DIAMETER, 0), s3d.arc(center=(RADIUS, 0), r=RADIUS, start=0, end=180), (0, -LOWER_EXTENSION), (DIAMETER, -LOWER_EXTENSION)])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(shape, z=OFFSET_DISTANCE)
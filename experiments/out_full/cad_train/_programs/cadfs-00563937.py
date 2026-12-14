import sand3d as s3d

RADIUS = 50.8
DEPTH = 508.0
OFFSET_DISTANCE = 25.4

quarter = s3d.extrude("Quarter cylinder", s3d.poly([(-RADIUS / 2, -RADIUS / 2), (RADIUS / 2, -RADIUS / 2), s3d.arc(center=(-RADIUS / 2, -RADIUS / 2), r=RADIUS, start=0, end=90)]), DEPTH)
s3d.at(quarter, z=0)
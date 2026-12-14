import sand3d as s3d

ARC_RADIUS = 23.0
LEFT_EXTENSION = 38.0
RIGHT_EXTENSION = 38.0
BASE_TO_TOP = 25.0
DEPTH = 3.0

profile = s3d.poly([
    (-LEFT_EXTENSION, 0),
    (-LEFT_EXTENSION, -BASE_TO_TOP),
    (RIGHT_EXTENSION, -BASE_TO_TOP),
    (RIGHT_EXTENSION, 0),
    s3d.arc(center=(0, 0), r=ARC_RADIUS, start=0, end=180),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)

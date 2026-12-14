import sand3d as s3d

LENGTH = 140.0
HEIGHT = 40.0
DEPTH = 13.8
TOP_LEFT_RADIUS = 7.97
EDGE_RADIUS = 5.0

left = -LENGTH / 2
right = LENGTH / 2
bottom = -HEIGHT / 2
top = HEIGHT / 2
cx = left + TOP_LEFT_RADIUS
cy = top - TOP_LEFT_RADIUS
profile = s3d.poly([
    (left, bottom),
    (right, bottom),
    (right, top),
    (cx, top),
    s3d.arc(center=(cx, cy), r=TOP_LEFT_RADIUS, start=90, end=180),
    (left, bottom),
])
part = s3d.extrude("ParametricShell", profile, DEPTH)
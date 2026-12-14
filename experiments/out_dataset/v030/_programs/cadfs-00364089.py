import sand3d as s3d

INNER_RADIUS = 3.0
OUTER_RADIUS = 4.5
EXTENSION_LENGTH = 11.0
END_ROUND_RADIUS = 0.75
EXTRUSION_DEPTH = 15.0
HOLE_RADIUS = 1.25
HOLE_DEPTH = 8.2
HOLE_CENTER_X = 8.25
HOLE_CENTER_Y = 7.5

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=-90, end=180),
    s3d.arc(center=(-3.75, -1.0), r=END_ROUND_RADIUS, start=180, end=360),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=180, end=-90),
    (-EXTENSION_LENGTH, -OUTER_RADIUS),
    (-EXTENSION_LENGTH, -INNER_RADIUS),
])
body = s3d.extrude("C_profile", profile, EXTRUSION_DEPTH)
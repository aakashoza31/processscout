import sand3d as s3d

LOWER_RADIUS = 12.7
UPPER_RADIUS = 6.35
UPPER_CENTER_Y = 12.7
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=LOWER_RADIUS, start=150, end=390),
    (UPPER_RADIUS * 0.866, UPPER_CENTER_Y + UPPER_RADIUS * 0.5),
    s3d.arc(center=(0, UPPER_CENTER_Y), r=UPPER_RADIUS, start=30, end=150),
])
part = s3d.extrude("ParametricExtrusion", profile, EXTRUSION_DEPTH)
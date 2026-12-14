import sand3d as s3d

SIDE = 33.0
DEPTH = 20.0
FILLET_RADIUS = 10.0

half_side = SIDE / 2
corner = half_side - FILLET_RADIUS
profile = s3d.poly([
    (-half_side, -half_side),
    (half_side, -half_side),
    (half_side, corner),
    s3d.arc(center=(corner, corner), r=FILLET_RADIUS, start=0, end=90),
    (-corner, half_side),
    s3d.arc(center=(-corner, corner), r=FILLET_RADIUS, start=90, end=180),
])
part = s3d.extrude("FilletedExtrusion", profile, DEPTH)
import sand3d as s3d

DEPTH = 3.175
HOLE_DIAMETER = 3.175

# Centred sketch outline points in millimetres, rounded to 0.01; each arc run follows the original profile's midpoint and endpoint.
OUTLINE = [
    (12.12, 15.30),
    s3d.arc(through=(-7.27, 7.27), to=(-15.30, -12.12)),
    s3d.arc(through=(-12.12, -15.31), to=(-8.93, -12.12)),
    s3d.arc(through=(-1.57, 1.57), to=(13.24, 9.13)),
    s3d.arc(through=(15.31, 12.12), to=(12.12, 8.93)),
]
profile = s3d.poly(OUTLINE)
part = s3d.extrude("Extruded profile", profile, DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=(8.94, 12.12))
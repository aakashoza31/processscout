import sand3d as s3d
LENGTH = 101.53
WIDTH = 50
END_RADIUS = 5
EXTRUSION_DEPTH = 15
EXTRUSION_OFFSET = 25
ROUNDED_END = LENGTH + END_RADIUS
profile = s3d.poly([
    (-ROUNDED_END / 2, WIDTH / 2),
    (LENGTH - ROUNDED_END / 2, WIDTH / 2),
    s3d.arc(center=(LENGTH - ROUNDED_END / 2, WIDTH / 2 - END_RADIUS), r=END_RADIUS, start=90, end=0),
    (ROUNDED_END / 2, -WIDTH / 2 + END_RADIUS),
    s3d.arc(center=(LENGTH - ROUNDED_END / 2, -WIDTH / 2 + END_RADIUS), r=END_RADIUS, start=0, end=-90),
    (-ROUNDED_END / 2, -WIDTH / 2),
])
s3d.extrude("ParametricRoundedBlock", profile, EXTRUSION_DEPTH)
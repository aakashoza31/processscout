import sand3d as s3d

HALF_WIDTH = 10
CORNER_RADIUS = 5
DEPTH = 10

profile = s3d.poly([
    (-HALF_WIDTH, HALF_WIDTH),
    (HALF_WIDTH - CORNER_RADIUS, HALF_WIDTH),
    s3d.arc(center=(HALF_WIDTH - CORNER_RADIUS, HALF_WIDTH - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=0),
    s3d.arc(center=(HALF_WIDTH - CORNER_RADIUS, -HALF_WIDTH + CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=-90),
    s3d.arc(center=(-HALF_WIDTH + CORNER_RADIUS, -HALF_WIDTH + CORNER_RADIUS), r=CORNER_RADIUS, start=-90, end=-180),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)
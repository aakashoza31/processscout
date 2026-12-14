import sand3d as s3d
LENGTH = 254
HEIGHT = 152.4
DEPTH = 127
TOP_EDGE_RADIUS = 25.4

profile = s3d.poly([
    (-LENGTH / 2, 0),
    (LENGTH / 2, 0),
    (LENGTH / 2, HEIGHT - TOP_EDGE_RADIUS),
    s3d.arc(center=(LENGTH / 2 - TOP_EDGE_RADIUS, HEIGHT - TOP_EDGE_RADIUS), r=TOP_EDGE_RADIUS, start=0, end=90),
    (-(LENGTH / 2 - TOP_EDGE_RADIUS), HEIGHT),
    s3d.arc(center=(-LENGTH / 2 + TOP_EDGE_RADIUS, HEIGHT - TOP_EDGE_RADIUS), r=TOP_EDGE_RADIUS, start=90, end=180),
    (-LENGTH / 2, 0),
])
block = s3d.extrude("Rounded block", profile, DEPTH)
s3d.at(block, rx=90, y=DEPTH / 2)
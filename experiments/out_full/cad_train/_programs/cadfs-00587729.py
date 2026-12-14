import sand3d as s3d

WIDTH = 80
HEIGHT = 100
CORNER_RADIUS = 6.35
OFFSET_DISTANCE = 25
DEPTH = 40

profile = s3d.poly([
    s3d.arc(center=(CORNER_RADIUS, -CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
    (0, -HEIGHT),
    (WIDTH, -HEIGHT),
    (WIDTH, 0),
])
part = s3d.extrude("RoundedExtrusion", profile, DEPTH)
s3d.at(part, z=0)
s3d.transform(part, z=-(OFFSET_DISTANCE + DEPTH))
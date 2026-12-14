import sand3d as s3d

OUTER_RADIUS = 5
INNER_RADIUS = 3.5
LENGTH = 145

section = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=0),
])
rod = s3d.extrude("HalfAnnularRod", section, LENGTH)
s3d.at(rod, rx=90, y=LENGTH / 2)

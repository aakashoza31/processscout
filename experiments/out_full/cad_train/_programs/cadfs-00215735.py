import sand3d as s3d

INNER_RADIUS = 25.4
OUTER_RADIUS = 30.4
EXTRUSION_DEPTH = 1100

profile = s3d.poly([
    s3d.arc(center=(0, OUTER_RADIUS), r=INNER_RADIUS, start=180, end=360),
    s3d.arc(center=(0, OUTER_RADIUS), r=OUTER_RADIUS, start=360, end=180),
])
part = s3d.extrude("SemiAnnularExtrusion", profile, EXTRUSION_DEPTH)
part = s3d.at(part, rx=90, y=-EXTRUSION_DEPTH / 2)

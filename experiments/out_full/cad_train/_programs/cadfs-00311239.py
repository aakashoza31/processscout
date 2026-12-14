import sand3d as s3d

OUTER_RADIUS = 200.0
INNER_RADIUS = 196.35
HEIGHT = 316.0
CENTER_X = -165.08

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180),
    (0, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=0),
])
band = s3d.extrude("CurvedShell", profile, HEIGHT)
s3d.at(band, y=-100)

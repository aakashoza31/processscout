import sand3d as s3d

WIDTH = 200.0
OUTER_RADIUS = 406.0
INNER_RADIUS = 406.0
HEIGHT = 10.0

profile = s3d.poly([
    s3d.arc(center=(0, -399.15), r=OUTER_RADIUS, start=75.8, end=104.2),
    (-100, -2.67),
    s3d.arc(center=(0, -396.15), r=INNER_RADIUS, start=104.2, end=75.8),
    (100, -5.67),
])
strip = s3d.extrude("curved_strip", profile, HEIGHT)
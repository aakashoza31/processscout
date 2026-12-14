import sand3d as s3d

OUTER_EXTENT = 58
INNER_OFFSET = 8
STRAIGHT_END = 38
SHOULDER = 50
THICKNESS = 14
EDGE_RADIUS = 7
HOLE_RADIUS = 3.3
HOLE_Y = 0

profile = s3d.poly([
    s3d.arc(center=(0, 50), r=8, start=90, end=0),
    (8, 38),
    s3d.arc(center=(38, 38), r=30, start=180, end=270),
    (50, 8),
    s3d.arc(center=(50, 0), r=8, start=90, end=0),
    s3d.arc(center=(50, 0), r=8, start=0, end=-90),
    (38, -8),
    s3d.arc(center=(38, -38), r=30, start=90, end=180),
    (8, -50),
    s3d.arc(center=(0, -50), r=8, start=0, end=-90),
    s3d.arc(center=(0, -50), r=8, start=-90, end=-180),
    (-8, -38),
    s3d.arc(center=(-38, -38), r=30, start=0, end=90),
    (-50, -8),
    s3d.arc(center=(-50, 0), r=8, start=-90, end=-180),
    s3d.arc(center=(-50, 0), r=8, start=180, end=90),
    (-38, 8),
    s3d.arc(center=(-38, 38), r=30, start=-90, end=0),
    (-8, 50),
    s3d.arc(center=(0, 50), r=8, start=180, end=90),
])
plate = s3d.extrude("CrossPlate", profile, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, HOLE_Y))
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")
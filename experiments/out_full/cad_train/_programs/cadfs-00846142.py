import sand3d as s3d

THICKNESS = 3.0
OUTER_RADIUS = 8.95
TOP_HOLE_RADIUS = 2.0

# Outline coordinates are the sketch vertices translated to the bounding-box centre; the two arcs are the rounded cap and notch.
outline = s3d.poly([
    (-8.95, 63.03),
    (-8.95, 23.03),
    (-28.95, -71.97),
    (-14.95, -71.97),
    (-7.09, -30.87),
    s3d.arc(center=(0, -24.30), r=8.95, start=180, end=0),
    (8.95, -30.87),
    (14.95, -71.97),
    (28.95, -71.97),
    (8.95, 23.03),
    s3d.arc(center=(0, 63.03), r=8.95, start=0, end=180),
])
bracket = s3d.extrude("Bracket", outline, THICKNESS)
s3d.hole(bracket, TOP_HOLE_RADIUS * 2, on=(0, 63.025))
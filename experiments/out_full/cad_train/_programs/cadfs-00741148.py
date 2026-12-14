import sand3d as s3d
OUTER_RADIUS = 17.5
HALF_SQUARE = 10.0
CORNER_RADIUS = 3.0
EXTRUSION_HALF_DEPTH = 25.0
CUTTER_MARGIN = 2.0
STRAIGHT_EXTENT = HALF_SQUARE - CORNER_RADIUS
body = s3d.cylinder("Body", 2 * OUTER_RADIUS, 2 * EXTRUSION_HALF_DEPTH)
opening = s3d.poly([
    s3d.arc(center=(STRAIGHT_EXTENT, -STRAIGHT_EXTENT), r=CORNER_RADIUS, start=-90, end=0),
    s3d.arc(center=(STRAIGHT_EXTENT, STRAIGHT_EXTENT), r=CORNER_RADIUS, start=0, end=90),
    s3d.arc(center=(-STRAIGHT_EXTENT, STRAIGHT_EXTENT), r=CORNER_RADIUS, start=90, end=180),
    s3d.arc(center=(-STRAIGHT_EXTENT, -STRAIGHT_EXTENT), r=CORNER_RADIUS, start=180, end=270),
])
cutter = s3d.at(s3d.extrude("Rounded square cutter", opening, 2 * (EXTRUSION_HALF_DEPTH + CUTTER_MARGIN)), z=-CUTTER_MARGIN)
s3d.cut(body, cutter)
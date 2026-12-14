import sand3d as s3d
CENTER_X = -43.37
CENTER_Y = 33.11
OUTER_RADIUS = 12.25
INNER_RADIUS = 8.75
LEFT_X = -55.62
TOP_Y = 45.36
BOTTOM_Y = 21.2
BOTTOM_CENTER_Y = 20.85
EXTRUDE_DEPTH = 9.0
OFFSET_DISTANCE = 25.0
outer = s3d.poly([
    (LEFT_X - CENTER_X, BOTTOM_Y - CENTER_Y),
    (0, BOTTOM_CENTER_Y - CENTER_Y),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=-90, end=90),
    (LEFT_X - CENTER_X, TOP_Y - CENTER_Y),
])
body = s3d.extrude("D_washer", outer, EXTRUDE_DEPTH)
s3d.hole(body, 2 * INNER_RADIUS, on=(0, 0))
import sand3d as s3d

OUTER_RADIUS = 19.05
INNER_RADIUS = 6.35
HEIGHT = 50.8
SHORT_EXTENSION = 31.75
LONG_EXTENSION = 63.5
EXTENSION_OFFSET = 25.4
HOLE_DIAMETER = 13.49
HOLE_SPACING_VERTICAL = 25.4
HOLE_LOWER_HEIGHT = 12.7

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=180, end=0),
    (OUTER_RADIUS, -SHORT_EXTENSION),
    (INNER_RADIUS, -SHORT_EXTENSION),
    (INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=0, end=180),
    (-INNER_RADIUS, -LONG_EXTENSION),
    (-OUTER_RADIUS, -LONG_EXTENSION),
])
bracket = s3d.extrude("ClevisBracket", profile, HEIGHT)
s3d.hole(bracket, HOLE_DIAMETER, on=[
    s3d.Frame((0, HOLE_LOWER_HEIGHT, EXTENSION_OFFSET), normal=(1, 0, 0)),
    s3d.Frame((0, HOLE_LOWER_HEIGHT + HOLE_SPACING_VERTICAL, EXTENSION_OFFSET), normal=(1, 0, 0)),
])
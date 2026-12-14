import sand3d as s3d

OUTER_RADIUS = 20.32
EXTRUSION_DEPTH = 5
OFFSET_DISTANCE = 25
TEXT_OUTER_RADIUS = OUTER_RADIUS * 0.78
TEXT_INNER_RADIUS = OUTER_RADIUS * 0.52
TEXT_OPENING_ANGLE = 58

body = s3d.cylinder("Circular extrusion", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
outer_start = TEXT_OPENING_ANGLE / 2
outer_end = 360 - TEXT_OPENING_ANGLE / 2
profile = s3d.poly([
    s3d.arc(r=TEXT_OUTER_RADIUS, start=outer_start, end=outer_end),
    (TEXT_INNER_RADIUS * 0.866, -TEXT_INNER_RADIUS * 0.5),
    s3d.arc(r=TEXT_INNER_RADIUS, start=outer_end, end=outer_start),
    (TEXT_OUTER_RADIUS * 0.866, TEXT_OUTER_RADIUS * 0.5),
])
cutter = s3d.extrude("C-shaped text cut", profile, 15, on=s3d.Frame((0, 0, -5)))
s3d.cut(body, cutter)
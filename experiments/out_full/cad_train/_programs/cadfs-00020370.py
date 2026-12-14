import sand3d as s3d

BODY_DEPTH = 25.4
EDGE_ROUND = 6.35
HOLE_ROUND = 5.08
OUTER_RADIUS = 44.45
HOLE_RADIUS = 12.7
HOLE_OFFSET = 76.2
SIDE_ARC_RADIUS = 31.75

# The named outline gives the start, through, and end coordinates of its eight circular arc runs.
OUTLINE = [
    (-46.14, -43.63),
    s3d.arc(through=(0, -63.5), to=(46.14, -43.63)),
    s3d.arc(through=(59.35, -34.56), to=(75.12, -31.73)),
    s3d.arc(through=(107.95, 0), to=(75.12, 31.73)),
    s3d.arc(through=(59.35, 34.56), to=(46.14, 43.63)),
    s3d.arc(through=(0, 63.5), to=(-46.14, 43.63)),
    s3d.arc(through=(-59.35, 34.56), to=(-75.12, 31.73)),
    s3d.arc(through=(-107.95, 0), to=(-75.12, -31.73)),
    s3d.arc(through=(-59.35, -34.56), to=(-46.14, -43.63)),
]
profile = s3d.poly(OUTLINE)
part = s3d.extrude("Part", profile, BODY_DEPTH)
s3d.hole(part, OUTER_RADIUS * 2)
s3d.hole(part, HOLE_RADIUS * 2, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])
s3d.fillet(part, EDGE_ROUND, edges="top bottom")
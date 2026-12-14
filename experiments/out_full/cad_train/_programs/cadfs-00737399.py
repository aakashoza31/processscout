import sand3d as s3d

OUTER_HALF = 40
INNER_HALF = 35
EXTRUSION_DEPTH = 20
EXTRUSION_OFFSET = 25
HOLE_RADIUS = 4
HOLE_COUNT = 3
HOLE_SPACING = 30

frame = s3d.extrude("Frame", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), EXTRUSION_DEPTH)
opening = s3d.extrude("Opening", s3d.rect(2 * INNER_HALF, 2 * INNER_HALF), EXTRUSION_DEPTH + 2)
opening = s3d.at(opening, z=-1)
s3d.cut(frame, opening)
s3d.hole(frame, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).turn(ry=90), depth=2 * OUTER_HALF + 2)
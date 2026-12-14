import sand3d as s3d

PLATE_RADIUS = 44.45
PLATE_THICKNESS = 2.0
RADIAL_COUNT = 6
PATTERN_ROTATION = 30.0
INNER_RADIUS = 5.0
INNER_SLOT_WIDTH = 7.5
MIDDLE_RADIUS = 15.0
OUTER_RADIUS = 35.29
OUTER_SLOT_WIDTH = 13.613
CUT_DEPTH = PLATE_THICKNESS + 2.0
CIRCLE_SEGMENTS = 192

plate = s3d.extrude("Patterned circular plate", s3d.circle(2 * PLATE_RADIUS), PLATE_THICKNESS)
frames = s3d.ring(RADIAL_COUNT, 0, start=PATTERN_ROTATION)
slot = s3d.extrude("Radial slot tool", s3d.poly([(INNER_RADIUS, -INNER_SLOT_WIDTH / 2), (MIDDLE_RADIUS, -INNER_SLOT_WIDTH / 2), (OUTER_RADIUS, 0), (MIDDLE_RADIUS, INNER_SLOT_WIDTH / 2), (INNER_RADIUS, INNER_SLOT_WIDTH / 2)]), CUT_DEPTH)
# Explicit local sketch coordinates, rounded to 0.01 mm, for the inner motif opening.
INNER_MOTIF_POINTS = [(4.95, 0), (10.71, -3.71), (18.00, -3.71), (14.29, 0), (18.00, 3.71), (10.71, 3.71)]
# Explicit local sketch coordinates, rounded to 0.01 mm, for the outer motif opening.
OUTER_MOTIF_POINTS = [(25.66, -9.63), (35.29, 0), (25.66, 9.63), (20.68, 4.64), (25.65, 0), (20.68, -4.64)]
inner_motif = s3d.extrude("Inner motif tool", s3d.poly(INNER_MOTIF_POINTS), CUT_DEPTH)
outer_motif = s3d.extrude("Outer motif tool", s3d.poly(OUTER_MOTIF_POINTS), CUT_DEPTH)
s3d.cut(plate, s3d.at(slot, on=frames), s3d.at(inner_motif, on=frames), s3d.at(outer_motif, on=frames))
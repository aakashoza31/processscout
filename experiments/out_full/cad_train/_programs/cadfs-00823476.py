import sand3d as s3d

OUTER_RADIUS = 19.05
PLATE_THICKNESS = 2.5
GROOVE_INNER_RADIUS = 6.35
GROOVE_OUTER_RADIUS = 6.375
GROOVE_DEPTH = 0.5
SEGMENTS = 192
PLATE_BOTTOM = 0.0

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
outer_cutter = s3d.at(s3d.cylinder("groove cutter", 2 * GROOVE_OUTER_RADIUS, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, outer_cutter)
inner_fill = s3d.at(s3d.cylinder("groove island", 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH), z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.join(plate, inner_fill)
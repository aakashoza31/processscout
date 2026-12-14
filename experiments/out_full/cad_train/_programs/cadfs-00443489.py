import sand3d as s3d

OUTER_RADIUS = 27.5
INNER_RADIUS = 22.5
THICKNESS = 10.0
TEXT_SIZE = 14.0
ENGRAVING_DEPTH = 1.5

# Irregular hole centres transcribed from the sketch and rounded to 0.01 mm.
HOLE_POINTS = [(-17.22, -4.56), (-17.16, 4.97), (18.54, 3.68), (17.42, -3.88)]
HOLE_RADII = [1.5, 2.0, 1.0, 2.0]

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADII[0], on=HOLE_POINTS[0])
s3d.hole(plate, 2 * HOLE_RADII[1], on=HOLE_POINTS[1])
s3d.hole(plate, 2 * HOLE_RADII[2], on=HOLE_POINTS[2])
s3d.hole(plate, 2 * HOLE_RADII[3], on=HOLE_POINTS[3])
text_tool = s3d.at(s3d.extrude("engraving", s3d.text("KV", TEXT_SIZE), ENGRAVING_DEPTH), z=THICKNESS - ENGRAVING_DEPTH)
s3d.cut(plate, text_tool)
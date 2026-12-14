import sand3d as s3d

OUTER_WIDTH = 230.0
OUTER_HEIGHT = 200.0
PLATE_THICKNESS = 0.4
INNER_WIDTH = 130.0
INNER_HEIGHT = 100.0
HOLE_DIAMETER = 3.0

plate = s3d.extrude("plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), PLATE_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), PLATE_THICKNESS + 2.0, both=True)
s3d.cut(plate, s3d.at(opening, z=PLATE_THICKNESS / 2))
# Hole centres from the sketch, expressed relative to the centred outer plate.
HOLE_CENTRES = [(-53.50, -53.00), (55.00, -53.00), (63.50, 53.00), (-55.00, 53.00), (-90.00, -75.00), (90.00, -75.00), (-90.00, 75.00), (90.00, 75.00)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)
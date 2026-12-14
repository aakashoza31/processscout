import sand3d as s3d

BASE_DEPTH = 12.0
TUBE_OUTER_RADIUS = 15.0
TUBE_INNER_RADIUS = 10.92
TUBE_HEIGHT = 55.0

# Centred plate outline in millimetres, shifted from the four sketch corners by the bounding-box centre.
PLATE_OUTLINE = [(-44.31, 25.57), (40.69, 29.30), (44.31, -24.88), (-40.66, -29.30)]
# Tube centre, shifted by the plate bounding-box centre and rounded to hundredths.
TUBE_CENTRE = (-2.77, -0.79)
base = s3d.extrude("Base", s3d.poly(PLATE_OUTLINE), BASE_DEPTH)
tube = s3d.at(s3d.tube("Tube", 2 * TUBE_OUTER_RADIUS, 2 * TUBE_INNER_RADIUS, TUBE_HEIGHT), x=TUBE_CENTRE[0], y=TUBE_CENTRE[1])

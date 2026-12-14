import sand3d as s3d
OUTER_RADIUS = 43.32
PLATE_THICKNESS = 0.4064
PLANE_OFFSET = 25.4
SLOT_HALF_WIDTH = 23.66
SLOT_HALF_HEIGHT = 8.53
HOLE_RADIUS = 6.69
# Four measured hole centres from the source sketch, in millimetres to 0.01.
HOLE_CENTERS = [(18.30, -24.16), (18.30, 21.56), (-19.80, -24.16), (-19.80, 21.56)]
plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.cut(plate, s3d.extrude("slot", s3d.rect(2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_HEIGHT), PLATE_THICKNESS * 4, both=True))
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)
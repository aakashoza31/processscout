import sand3d as s3d

PLATE_WIDTH = 226.93
PLATE_HEIGHT = 134.55
THICKNESS = 5.08
CORNER_RADIUS = 23.8125
MAIN_HOLE_DIAMETER = 25.4
SMALL_HOLE_DIAMETER = 3.4544
REAR_HOLE_DIAMETER_1 = 12.23
REAR_HOLE_DIAMETER_2 = 11.18

# Sketch hole centres in mm, translated to plate-centred coordinates and rounded to 0.01 mm.
HOLE_CENTRES = [
    (89.65, 43.46),
    (73.16, 52.99),
    (106.15, 52.99),
    (89.65, 24.41),
    (-71.79, -51.01),
    (71.79, -51.01),
]

plate = s3d.extrude("Plate", s3d.poly([(-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - CORNER_RADIUS), s3d.arc(center=(PLATE_WIDTH / 2 - CORNER_RADIUS, PLATE_HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90), (-PLATE_WIDTH / 2, PLATE_HEIGHT / 2)]), THICKNESS)
s3d.hole(plate, MAIN_HOLE_DIAMETER, on=[HOLE_CENTRES[0]])
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=HOLE_CENTRES[1:4])
s3d.hole(plate, REAR_HOLE_DIAMETER_1, on=[HOLE_CENTRES[4]])
s3d.hole(plate, REAR_HOLE_DIAMETER_2, on=[HOLE_CENTRES[5]])
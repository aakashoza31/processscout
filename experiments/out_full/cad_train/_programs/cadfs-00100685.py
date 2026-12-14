import sand3d as s3d

PLATE_WIDTH = 130.18
PLATE_HEIGHT = 92.81
PLATE_THICKNESS = 2.3
HOLE_DIAMETER = 2.8
COUNTERSINK_DIAMETER = 5.1
COUNTERSINK_ANGLE = 90.0

# OUTLINE_POINTS: measured plate sketch coordinates rounded to 0.01 mm.
OUTLINE_POINTS = [
    (0.94, 14.76),
    s3d.arc(through=(1.71, 4.95), to=(10.52, 0.55)),
    (89.22, 4.68),
    s3d.arc(through=(94.03, 6.29), to=(97.33, 10.15)),
    (129.24, 78.58),
    s3d.arc(through=(128.61, 88.18), to=(120.18, 92.81)),
    (43.38, 92.81),
    s3d.arc(through=(38.28, 91.32), to=(34.77, 87.32)),
    (0.94, 14.76),
]
plate = s3d.extrude("Plate", s3d.poly(OUTLINE_POINTS), PLATE_THICKNESS)
# HOLE_POINTS: measured countersunk-hole centres in the source sketch, rounded to 0.01 mm.
HOLE_POINTS = [(21.46, 50.50), (75.68, 89.31), (108.56, 42.50), (56.50, 6.47)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POINTS[0], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POINTS[1], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POINTS[2], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POINTS[3], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.transform(plate, x=-65.087, y=-46.68)
import sand3d as s3d

THICKNESS = 9.144
HOLE_DIAMETER = 6.7564
COUNTERSINK_DIAMETER = 13.4874
COUNTERSINK_ANGLE = 82

# Rounded perimeter profile points; coordinates are rounded to 0.01 mm from the source outline.
ROUNDED_PERIMETER = [
    (-73.67, 8.50),
    (75.80, 8.50),
    s3d.arc(through=(80.67, 6.48), to=(82.68, 1.61)),
    (82.68, 1.61),
    (82.68, -2.89),
    s3d.arc(through=(81.04, -6.85), to=(76.65, -8.50)),
    (77.07, -8.50),
    (-75.11, -8.50),
    s3d.arc(through=(-80.46, -6.28), to=(-82.68, -0.92)),
    (-82.68, -0.92),
    (-82.68, 1.58),
    s3d.arc(through=(-80.04, 5.86), to=(-73.67, 8.50)),
]

plate = s3d.extrude("RoundedBar", s3d.poly(ROUNDED_PERIMETER), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=(-38.44, -0.26))
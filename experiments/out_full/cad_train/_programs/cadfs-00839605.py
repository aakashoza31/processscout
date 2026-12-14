import sand3d as s3d

HOLE_DIAMETER = 22.4
THICKNESS = 7.0

# Sketch outline vertices and three-point arc controls, recentered on its bounding box.
OUTLINE = [
    (-2.01, 39.54), (-19.38, 9.60),
    s3d.arc(through=(-15.53, -3.89), to=(-29.15, -7.25)),
    (-46.12, -36.52),
    s3d.arc(through=(-46.02, -39.00), to=(-43.92, -40.32)),
    (-10.00, -40.32),
    s3d.arc(through=(-0.27, -30.14), to=(9.47, -40.32)),
    (43.73, -40.32),
    s3d.arc(through=(46.02, -39.11), to=(46.12, -36.54)),
    (28.76, -6.99),
    s3d.arc(through=(14.89, -3.86), to=(18.91, 9.78)),
    (1.48, 39.44),
    s3d.arc(through=(-0.25, 40.32), to=(-2.01, 39.54)),
]
HOLES = [(-0.31, -12.60), (-0.31, 15.56), (-24.70, -26.68), (24.08, -26.68)]

plate = s3d.extrude("Plate", s3d.poly(OUTLINE), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLES)
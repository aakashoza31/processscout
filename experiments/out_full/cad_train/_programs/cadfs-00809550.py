import sand3d as s3d
OUTER_EXTENT = 13.0
RIGHT_OUTER_EXTENT = 12.78
PLATE_THICKNESS = 1.5
CENTER_HOLE_RADIUS = 4.6
CORNER_HOLE_RADIUS = 1.53
CORNER_OFFSET = 9.5
X_SHIFT = (OUTER_EXTENT - RIGHT_OUTER_EXTENT) / 2
# Quadratic-side control points, translated to centre the asymmetric outer boundary; listed in perimeter order.
OUTLINE_POINTS = [
    (-12.89, 0), (-5.88, 5.99), (0.11, 13),
    (5.99, 6.01), (12.89, 0),
    (5.99, -6.01), (0.11, -13),
    (-5.88, -5.99), (-12.89, 0)
]
outline = s3d.spline(OUTLINE_POINTS, closed=True)
plate = s3d.extrude("Plate", outline, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2, on=(X_SHIFT, 0))
s3d.hole(plate, CORNER_HOLE_RADIUS * 2, on=[(-CORNER_OFFSET + X_SHIFT, 0), (CORNER_OFFSET + X_SHIFT, 0), (X_SHIFT, CORNER_OFFSET), (X_SHIFT, -CORNER_OFFSET)])
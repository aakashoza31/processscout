import sand3d as s3d

WIDTH = 508.0
HEIGHT = 300.0
THICKNESS = 21.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
# Opening boundary arc endpoints and midpoints, measured in millimetres from the plate centre.
OPENING_POINTS = [
    (189.75, 58.04),
    (0.00, 100.00),
    (-189.75, 58.04),
    (-202.62, 43.84),
    (-201.42, 24.72),
    (0.00, -100.00),
    (201.42, 24.72),
    (202.62, 43.84),
]
opening = s3d.spline(OPENING_POINTS, closed=True)
tool = s3d.extrude("Opening", opening, THICKNESS * 2, both=True)
s3d.cut(plate, tool)

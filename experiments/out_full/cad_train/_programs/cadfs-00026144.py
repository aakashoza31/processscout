import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_HEIGHT = 107.8
PLATE_THICKNESS = 10.0
OUTER_RADIUS = 5.0
NOTCH_LEFT = 20.2
NOTCH_RIGHT = 30.2
NOTCH_TOP = 29.87
HOLE_DIAMETER = 3.0

plate = s3d.extrude("plate", s3d.poly([
    s3d.arc(center=(-32.5, -48.9), r=OUTER_RADIUS, start=180, end=270),
    (NOTCH_LEFT, -53.9),
    (NOTCH_LEFT, NOTCH_TOP),
    s3d.arc(center=(25.2, NOTCH_TOP), r=5.0, start=180, end=0),
    (NOTCH_RIGHT, -53.9),
    (32.5, -53.9),
    s3d.arc(center=(32.5, -48.9), r=OUTER_RADIUS, start=270, end=360),
    s3d.arc(center=(32.5, 48.9), r=OUTER_RADIUS, start=0, end=90),
    s3d.arc(center=(-32.5, 48.9), r=OUTER_RADIUS, start=90, end=180),
]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(0, 25), (15, 0), (0, -25), (-15, 0), (-32.75, 18.6), (32.75, 18.6), (0, -31.4)])
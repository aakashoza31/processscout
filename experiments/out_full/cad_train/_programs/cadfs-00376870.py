import sand3d as s3d

WIDTH = 140.0
HEIGHT = 130.0
PLATE_DEPTH = 3.0
CORNER_RADIUS = 10.0
SLOT_RADIUS = 3.5
SLOT_HALF_STRAIGHT = 5.0

plate = s3d.extrude("Plate", s3d.poly([
    (-70, -65), (60, -65),
    s3d.arc(center=(50, -55), r=10, start=-90, end=0),
    (70, 0),
    s3d.arc(center=(50, 0), r=10, start=0, end=90),
    (40, 10),
    s3d.arc(center=(40, 45), r=10, start=-90, end=-180),
    (30, 55),
    s3d.arc(center=(10, 55), r=10, start=0, end=90),
    (10, 65),
    s3d.arc(center=(0, 65), r=10, start=0, end=90),
    (-70, 65),
    s3d.arc(center=(-70, 55), r=10, start=90, end=180),
    (-80, -55),
    s3d.arc(center=(-70, -55), r=10, start=180, end=270),
]), PLATE_DEPTH)

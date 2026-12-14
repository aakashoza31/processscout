import sand3d as s3d

LENGTH = 88.9
WIDTH = 50.8
THICKNESS = 0.1
HOLE_DIAMETER = 2.54
NOTCH_DIAMETER = 12.7
plate = s3d.extrude("Plate", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (NOTCH_DIAMETER / 2, WIDTH / 2), s3d.arc(center=(0, WIDTH / 2), r=NOTCH_DIAMETER / 2, start=0, end=-180), (-NOTCH_DIAMETER / 2, WIDTH / 2), (-LENGTH / 2, WIDTH / 2)]), THICKNESS)
hole_points = [(0, 0), (12.7, 0), (0, 12.7), (-12.7, 0), (0, -12.7), (-LENGTH / 2 + 12.7, 0), (-LENGTH / 2 + 12.7, WIDTH / 2 - 9.525), (-LENGTH / 2 + 12.7, -WIDTH / 2 + 12.7), (LENGTH / 2 - 12.7, -WIDTH / 2 + 12.7), (LENGTH / 2 - 12.7, 0), (LENGTH / 2 - 12.7, WIDTH / 2 - 9.525)]
s3d.hole(plate, HOLE_DIAMETER, on=hole_points)
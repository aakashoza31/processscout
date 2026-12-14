import sand3d as s3d
LENGTH = 1625.6
WIDTH = 558.8
THICKNESS = 38.1
NOTCH_SIZE = 88.9
plate = s3d.extrude("mesh", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (-LENGTH / 2 + NOTCH_SIZE, WIDTH / 2), (-LENGTH / 2 + NOTCH_SIZE, WIDTH / 2 - NOTCH_SIZE), (-LENGTH / 2, WIDTH / 2 - NOTCH_SIZE)]), THICKNESS)
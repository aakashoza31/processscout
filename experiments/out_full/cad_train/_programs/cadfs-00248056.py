import sand3d as s3d

LENGTH = 750
WIDTH = 167.2
THICKNESS = 2
NOTCH_DEPTH = 35
NOTCH_WIDTH = 18
HOLE_D = 3

outline = s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2 - 70, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2 + 25), (LENGTH / 2, WIDTH / 2 - 20), (LENGTH / 2 - 55, WIDTH / 2), (LENGTH / 2 - 55, WIDTH / 2 - NOTCH_DEPTH), (LENGTH / 2 - 55 - NOTCH_WIDTH, WIDTH / 2 - NOTCH_DEPTH), (LENGTH / 2 - 55 - NOTCH_WIDTH, WIDTH / 2), (-LENGTH / 2 + 70, WIDTH / 2), (-LENGTH / 2 + 70, -WIDTH / 2 + NOTCH_DEPTH), (-LENGTH / 2 + 70 - NOTCH_WIDTH, -WIDTH / 2 + NOTCH_DEPTH), (-LENGTH / 2 + 70 - NOTCH_WIDTH, -WIDTH / 2), (-LENGTH / 2, -WIDTH / 2 + 25)], fillet=3)
plate = s3d.extrude("plate", outline, THICKNESS)
s3d.hole(plate, HOLE_D, on=[(-260, 0), (-90, 0), (90, 0), (260, 0)])
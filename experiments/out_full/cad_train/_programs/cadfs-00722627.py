import sand3d as s3d
LENGTH = 419.1
THICKNESS = 12.7
DEPTH = 177.8
OFFSET = 25.4
NOTCH_WIDTH = 12.7
NOTCH_HEIGHT = 3.175
NOTCH_STARTS = [0.0, 101.6, 203.2, 304.8]
plate = s3d.extrude("Plate", s3d.rect(LENGTH, THICKNESS), DEPTH)
plate = s3d.at(plate, z=0)
# The source's box is centred in x and y after normalization; notches open from the lower long edge.
for start in NOTCH_STARTS:
    cutter = s3d.box("NotchCutter", NOTCH_WIDTH, THICKNESS + NOTCH_HEIGHT, DEPTH)
    cutter = s3d.at(cutter, x=start + NOTCH_WIDTH / 2 - LENGTH / 2, y=(NOTCH_HEIGHT - THICKNESS) / 2, z=0)
    plate = s3d.cut(plate, cutter)
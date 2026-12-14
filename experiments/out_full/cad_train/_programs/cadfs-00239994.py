import sand3d as s3d

LENGTH = 1116.0125
HEIGHT = 207.01
THICKNESS = 19.05
NOTCH_DEPTH = 6.35
NOTCH_WIDTH = 6.35

plate = s3d.extrude("Plate", s3d.rect(LENGTH, HEIGHT), THICKNESS)
# Put the edge grooves directly into the plate by cutting with overshooting boxes.
top_tool = s3d.at(s3d.box("Top groove", LENGTH + 2, NOTCH_DEPTH, NOTCH_WIDTH), y=HEIGHT / 2 - NOTCH_DEPTH / 2, z=THICKNESS / 2 - NOTCH_WIDTH / 2)
lower_a = s3d.at(s3d.box("Lower groove A", LENGTH + 2, NOTCH_DEPTH, NOTCH_WIDTH), y=-HEIGHT / 2 + NOTCH_DEPTH / 2, z=THICKNESS - 3 * NOTCH_WIDTH / 2)
lower_b = s3d.at(s3d.box("Lower groove B", LENGTH + 2, NOTCH_DEPTH, NOTCH_WIDTH), y=-HEIGHT / 2 + NOTCH_DEPTH / 2, z=THICKNESS - NOTCH_WIDTH / 2)
s3d.cut(plate, top_tool, lower_a, lower_b)
import sand3d as s3d

LENGTH = 355.6
HEIGHT = 228.6
THICKNESS = 12.7
NOTCH_WIDTH = 12.7
NOTCH_HEIGHT = 12.7
NOTCH_PITCH = 25.4
NOTCH_COUNT = 9
EDGE_MARGIN = 12.7
RIGHT_OFFSET = 0.0638
GROOVE_WIDTH = 6.35
GROOVE_HEIGHT = 6.35
GROOVE_END_MARGIN = 12.7

plate = s3d.box("Plate", LENGTH, HEIGHT, THICKNESS)
# Rectangular edge interruptions are represented as a single set of grid-framed pockets.
left_cuts = s3d.box("Left notch tool", NOTCH_WIDTH, NOTCH_HEIGHT, THICKNESS + 2)
s3d.cut(plate, s3d.at(left_cuts, on=s3d.grid(1, NOTCH_COUNT, 0, NOTCH_PITCH).move(x=-LENGTH / 2 + NOTCH_WIDTH / 2, y=-HEIGHT / 2 + EDGE_MARGIN + NOTCH_HEIGHT / 2), z=-1))
right_cuts = s3d.box("Right notch tool", NOTCH_WIDTH, NOTCH_HEIGHT, THICKNESS + 2)
s3d.cut(plate, s3d.at(right_cuts, on=s3d.grid(1, NOTCH_COUNT, 0, NOTCH_PITCH).move(x=LENGTH / 2 - NOTCH_WIDTH / 2, y=-HEIGHT / 2 + EDGE_MARGIN + NOTCH_HEIGHT / 2 - RIGHT_OFFSET), z=-1))
groove = s3d.box("Lower groove tool", LENGTH - 2 * GROOVE_END_MARGIN, GROOVE_WIDTH, GROOVE_WIDTH)
s3d.cut(plate, s3d.at(groove, y=-HEIGHT / 2 + GROOVE_HEIGHT + GROOVE_WIDTH / 2, z=0))
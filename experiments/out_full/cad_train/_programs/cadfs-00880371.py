import sand3d as s3d

PLATE_WIDTH = 143.66
PLATE_DEPTH = 141
PLATE_THICKNESS = 4
WINDOW1_WIDTH = 75.2
WINDOW1_DEPTH = 114.2
WINDOW2_WIDTH = 25.66
WINDOW2_DEPTH = 60.32
WINDOW3_WIDTH = 26.5
WINDOW3_DEPTH = 36
HOLE_DIAMETER = 2.8
CUT_HEIGHT = PLATE_THICKNESS + 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
# Sketch window centres relative to the plate centre, in millimetres, rounded to 0.01.
window1 = s3d.at(s3d.extrude("Opening 1", s3d.rect(WINDOW1_WIDTH, WINDOW1_DEPTH), CUT_HEIGHT), x=-20.83, z=-1)
window2 = s3d.at(s3d.extrude("Opening 2", s3d.rect(WINDOW2_WIDTH, WINDOW2_DEPTH), CUT_HEIGHT), x=46, y=27, z=-1)
window3 = s3d.at(s3d.extrude("Opening 3", s3d.rect(WINDOW3_WIDTH, WINDOW3_DEPTH), CUT_HEIGHT), x=48.08, y=-34.82, z=-1)
s3d.cut(plate, window1, window2, window3)
# Mounting-hole centres relative to the plate centre, in millimetres, rounded to 0.01.
MOUNTING_HOLE_CENTRES = [(-16.77, -57.1), (-58.43, -57.1), (-58.43, 57.1), (-16.77, 57.1), (-66.83, -65.63), (-66.83, 65.5), (66.83, -65.5), (66.83, 65.5)]
s3d.hole(plate, HOLE_DIAMETER, on=MOUNTING_HOLE_CENTRES)
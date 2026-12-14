import sand3d as s3d

LEFT_X = -90.0
RIGHT_X = 65.84
BOTTOM_Y = 0.0
TOP_Y = 20.0
PLATE_THICKNESS = 8.0
HOLE_Y = 12.26
HOLE_R1 = 3.175
HOLE_R2 = 3.25
HOLE_R3 = 3.5
HOLE_R4 = 3.75
HOLE_R5 = 4.0
HOLE_R6 = 4.25
HOLE_R7 = 4.5

PLATE_LENGTH = RIGHT_X - LEFT_X
PLATE_WIDTH = TOP_Y - BOTTOM_Y
PLATE_CENTER_X = (LEFT_X + RIGHT_X) / 2
PLATE_CENTER_Y = (BOTTOM_Y + TOP_Y) / 2
# Hole centres relative to the plate centre, rounded to 0.01 mm from the sketch.
HOLE_CENTRES = [(-63.67, 2.26), (-39.75, 2.26), (-17.59, 2.26), (5.05, 2.26), (25.12, 2.26), (45.03, 2.26), (64.74, 2.26)]
plate = s3d.extrude("PerforatedPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_R1, on=HOLE_CENTRES[0])
s3d.hole(plate, 2 * HOLE_R2, on=HOLE_CENTRES[1])
s3d.hole(plate, 2 * HOLE_R3, on=HOLE_CENTRES[2])
s3d.hole(plate, 2 * HOLE_R4, on=HOLE_CENTRES[3])
s3d.hole(plate, 2 * HOLE_R5, on=HOLE_CENTRES[4])
s3d.hole(plate, 2 * HOLE_R6, on=HOLE_CENTRES[5])
s3d.hole(plate, 2 * HOLE_R7, on=HOLE_CENTRES[6])
import sand3d as s3d

PLATE_WIDTH = 226.06
PLATE_HEIGHT = 92.71
PLATE_THICKNESS = 5.08
SQUARE_PITCH = 25.4
LINE_WIDTH = 1.27
ENGRAVE_DEPTH = 1.27
PLATE_X_MIN = -12.7
PLATE_X_MAX = 213.36
PLATE_Y_MIN = -26.67
PLATE_Y_MAX = 66.04

plate = s3d.box("Backing plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
plate = s3d.at(plate, x=(PLATE_X_MIN + PLATE_X_MAX) / 2, y=(PLATE_Y_MIN + PLATE_Y_MAX) / 2)
for x in (-7, 18.4, 43.8, 69.2, 94.6, 120, 145.4, 170.8):
    plate = s3d.pocket(plate, s3d.rect(SQUARE_PITCH, LINE_WIDTH), depth=ENGRAVE_DEPTH, on=s3d.Frame((x + SQUARE_PITCH / 2, LINE_WIDTH / 2, PLATE_THICKNESS)))
    plate = s3d.pocket(plate, s3d.rect(SQUARE_PITCH, LINE_WIDTH), depth=ENGRAVE_DEPTH, on=s3d.Frame((x + SQUARE_PITCH / 2, SQUARE_PITCH - LINE_WIDTH / 2, PLATE_THICKNESS)))
for y in (0, 25.4, 50.8):
    if y + SQUARE_PITCH <= PLATE_Y_MAX:
        plate = s3d.pocket(plate, s3d.rect(LINE_WIDTH, SQUARE_PITCH), depth=ENGRAVE_DEPTH, on=s3d.Frame((-LINE_WIDTH / 2, y + SQUARE_PITCH / 2, PLATE_THICKNESS)))
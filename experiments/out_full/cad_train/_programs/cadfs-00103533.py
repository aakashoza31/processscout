import sand3d as s3d

STEP = 10.0
HALF_WIDTH = 6 * STEP
PLATE_DEPTH = 8 * STEP
THICKNESS = 10.0
HOLE_RADIUS = 6.0
SLOT_WIDTH = STEP
SLOT_HEIGHT = STEP

outline = [
    (0, 0), (2 * STEP, 0), (2 * STEP, -STEP), (5 * STEP, -STEP),
    (5 * STEP, -2 * STEP), (HALF_WIDTH, -2 * STEP), (HALF_WIDTH, -5 * STEP),
    (4 * STEP, -5 * STEP), (4 * STEP, -6 * STEP), (5 * STEP, -6 * STEP),
    (5 * STEP, -7 * STEP), (4 * STEP, -7 * STEP), (4 * STEP, -PLATE_DEPTH),
    (2 * STEP, -PLATE_DEPTH), (2 * STEP, -7 * STEP), (3 * STEP, -7 * STEP),
    (3 * STEP, -6 * STEP), (STEP, -6 * STEP), (STEP, -7 * STEP), (0, -7 * STEP),
    (-STEP, -7 * STEP), (-STEP, -6 * STEP), (-3 * STEP, -6 * STEP),
    (-3 * STEP, -7 * STEP), (-2 * STEP, -7 * STEP), (-2 * STEP, -PLATE_DEPTH),
    (-4 * STEP, -PLATE_DEPTH), (-4 * STEP, -7 * STEP), (-5 * STEP, -7 * STEP),
    (-5 * STEP, -6 * STEP), (-4 * STEP, -6 * STEP), (-4 * STEP, -5 * STEP),
    (-HALF_WIDTH, -5 * STEP), (-HALF_WIDTH, -2 * STEP), (-5 * STEP, -2 * STEP),
    (-5 * STEP, -STEP), (-2 * STEP, -STEP), (-2 * STEP, 0),
]
plate = s3d.extrude("Plate", s3d.poly(outline), THICKNESS)
s3d.transform(plate, y=4 * STEP)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, 4 * STEP - 12.0))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS + 1,
           on=s3d.Frame((-2 * STEP, 4 * STEP - 2.5 * STEP, THICKNESS)))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS + 1,
           on=s3d.Frame((2 * STEP, 4 * STEP - 2.5 * STEP, THICKNESS)))
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS + 1,
           on=s3d.Frame((0, 4 * STEP - 5 * STEP, THICKNESS)))
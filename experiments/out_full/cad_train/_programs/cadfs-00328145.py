import sand3d as s3d

OUTER_WIDTH = 75.0
OUTER_HEIGHT = 50.0
BORDER_INSET = 2.0
BASE_THICKNESS = 1.0
BORDER_HEIGHT = 1.0
TEXT_HEIGHT = 2.0
TEXT_WIDTH = 53.0
TEXT_SIZE = 18.0
BORDER_OVERLAP = 0.2

plate = s3d.box("MAGA_plate", OUTER_WIDTH, OUTER_HEIGHT, BASE_THICKNESS)
border = s3d.extrude("raised_border", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), BORDER_HEIGHT + BORDER_OVERLAP, on=plate.face("top"))
opening = s3d.extrude("border_opening", s3d.rect(OUTER_WIDTH - 2 * BORDER_INSET, OUTER_HEIGHT - 2 * BORDER_INSET), BORDER_HEIGHT + BORDER_OVERLAP, on=plate.face("top"))
s3d.cut(border, opening)
s3d.join(plate, border)
letters = s3d.extrude("MAGA_text", s3d.text("MAGA", TEXT_SIZE), TEXT_HEIGHT + BORDER_OVERLAP)
s3d.at(letters, z=BASE_THICKNESS - BORDER_OVERLAP)
s3d.join(plate, letters)

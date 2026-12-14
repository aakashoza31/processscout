import sand3d as s3d

OUTER_WIDTH = 150
OUTER_DEPTH = 150
INNER_WIDTH = 106.27
INNER_DEPTH = 106.66
PLATE_THICKNESS = 1.5
OPENING_X = 2.12
OPENING_Y = 0.0266

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), PLATE_THICKNESS)
opening = s3d.at(s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_DEPTH), PLATE_THICKNESS), x=OPENING_X, y=OPENING_Y)
s3d.cut(frame, opening)

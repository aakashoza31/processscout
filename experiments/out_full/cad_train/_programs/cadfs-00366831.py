import sand3d as s3d

OUTER_SIZE = 600.0
OPENING_SIZE = 400.0
EXTRUSION_DEPTH = 13.0

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_SIZE, OUTER_SIZE), EXTRUSION_DEPTH)
s3d.pocket(frame, s3d.rect(OPENING_SIZE, OPENING_SIZE), depth=EXTRUSION_DEPTH, on=frame.face("top"))
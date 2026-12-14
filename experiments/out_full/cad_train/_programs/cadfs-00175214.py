import sand3d as s3d

OUTER_LENGTH = 81.28
OUTER_HEIGHT = 25.4
OUTER_DEPTH = 12.7
WALL_THICKNESS = 2.54

frame = s3d.box("RectangularFrame", OUTER_LENGTH, OUTER_HEIGHT, OUTER_DEPTH)
s3d.pocket(frame, s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), depth=OUTER_DEPTH, on=frame.face("top"))
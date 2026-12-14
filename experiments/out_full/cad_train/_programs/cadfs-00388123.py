import sand3d as s3d
OUTER_HALF_X = 56.57
OUTER_HALF_Y = 58.99
HEIGHT = 76.2
OPENING_HALF_X = 41.8
OPENING_HALF_Y = 47.51
FILLET_RADIUS = 5.08

frame = s3d.extrude("frame", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y), HEIGHT)
s3d.pocket(frame, s3d.rect(2 * OPENING_HALF_X, 2 * OPENING_HALF_Y), depth=HEIGHT, on=frame.face("top"))
s3d.fillet(frame, FILLET_RADIUS, edges="top")
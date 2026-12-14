import sand3d as s3d

OUTER_HALF = 30
OPENING_HALF = 20.25
HOLE_OFFSET = 25
HOLE_RADIUS = 1.25
THICKNESS = 3.5

frame = s3d.extrude("Frame", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), THICKNESS)
s3d.pocket(frame, s3d.rect(2 * OPENING_HALF, 2 * OPENING_HALF), depth=THICKNESS, on=frame.face("top"))
s3d.hole(frame, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
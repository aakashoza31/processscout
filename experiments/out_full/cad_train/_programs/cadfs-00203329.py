import sand3d as s3d

WIDTH = 83.0
HEIGHT = 59.0
THICKNESS = 15.0
CORNER_RADIUS = 4.5
RELIEF_WIDTH = 8.0
RELIEF_DEPTH = 14.0
HOLE_RADIUS = 1.5
HOLE_X = 37.0
HOLE_Y = 25.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
relief_frames = s3d.grid(2, 2, WIDTH - RELIEF_WIDTH, HEIGHT - RELIEF_WIDTH, on=plate.face("top"))
s3d.pocket(plate, s3d.rect(RELIEF_WIDTH + 0.2, RELIEF_WIDTH + 0.2), RELIEF_DEPTH, on=relief_frames)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, HOLE_X * 2, HOLE_Y * 2))
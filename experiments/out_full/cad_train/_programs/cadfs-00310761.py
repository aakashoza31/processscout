import sand3d as s3d

OUTER_WIDTH = 508.0
OUTER_HEIGHT = 863.6
DEPTH = 25.4
HOLE_WIDTH = 306.05
HOLE_HEIGHT = 152.4
HOLE_PITCH = 254.0
HOLE_X = -0.627

plate = s3d.extrude("PerforatedPlate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
frames = s3d.grid(1, 3, 0, HOLE_PITCH, on=plate.face("top")).move(x=HOLE_X)
plate = s3d.pocket(plate, s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), depth=DEPTH, on=frames)
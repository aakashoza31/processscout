import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 18.0
PLATE_THICKNESS = 3.0
OUTER_CORNER_RADIUS = 5.0
WINDOW_LENGTH = 23.0
WINDOW_WIDTH = 12.5
# Source-specified symmetric x coordinates for the two rectangular windows.
WINDOW_CENTERS = (-33.5, 33.5)
HOLE_RADIUS = 1.0
# Source-specified x coordinates for the four holes, all centred on the plate width.
HOLE_CENTERS = (-47.375, -19.625, 19.625, 47.375)

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
# Place one profile at each source-specified window centre.
s3d.pocket(plate, s3d.rect(WINDOW_LENGTH, WINDOW_WIDTH), depth=PLATE_THICKNESS, on=[plate.face("top").move(x=WINDOW_CENTERS[0]), plate.face("top").move(x=WINDOW_CENTERS[1])])
# Hole points are the named source x coordinates on the plate centreline.
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(HOLE_CENTERS[0], 0), (HOLE_CENTERS[1], 0), (HOLE_CENTERS[2], 0), (HOLE_CENTERS[3], 0)])
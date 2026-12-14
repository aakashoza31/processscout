import sand3d as s3d

PLATE_THICKNESS = 2.5
POCKET_DEPTH = 1.5
POCKET_RADIUS = 6.25
POCKET_OFFSET_X = 0.303
# Sketch perimeter coordinates in millimetres, rounded to 0.01.
HEXAGON_VERTICES = [(8.24, 5.67), (9.03, -4.30), (0.79, -9.97), (-8.24, -5.67), (-9.03, 4.30), (-0.79, 9.97)]

plate = s3d.extrude("Hexagonal plate", s3d.poly(HEXAGON_VERTICES), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=plate.face("top").move(x=POCKET_OFFSET_X))
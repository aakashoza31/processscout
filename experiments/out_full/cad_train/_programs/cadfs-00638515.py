import sand3d as s3d

PLATE_WIDTH = 500
PLATE_HEIGHT = 400
PLATE_THICKNESS = 7
HOLE_RADIUS = 8.301
ROW_PITCH = 29.5
COLUMN_PITCH = 17.03

plate = s3d.extrude("PerforatedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
cutters = s3d.extrude("HexagonalCutter", s3d.polygon(6, 2 * HOLE_RADIUS), 21)
frames = s3d.grid(29, 13, COLUMN_PITCH, ROW_PITCH, stagger=True).move(x=-1.03, y=-13, z=-7)
cutters = s3d.at(cutters, on=frames)
s3d.cut(plate, cutters)
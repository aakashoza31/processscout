import sand3d as s3d
WIDTH = 80.0
BACK_HEIGHT = 60.0
FRONT_HEIGHT = 55.0
THICKNESS = 8.0
EDGE_OFFSET = 5.0
BEVEL = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
COLS = 3
ROWS = 2
plate = s3d.loft("WallMountPlate",
    s3d.at(s3d.rect(WIDTH, BACK_HEIGHT), on=s3d.Frame((0, -THICKNESS / 2, BACK_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))),
    s3d.at(s3d.rect(WIDTH - 2 * EDGE_OFFSET, FRONT_HEIGHT), on=s3d.Frame((0, THICKNESS / 2, BACK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))))
s3d.chamfer(plate, BEVEL)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(COLS, ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((0, -THICKNESS, BACK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))))
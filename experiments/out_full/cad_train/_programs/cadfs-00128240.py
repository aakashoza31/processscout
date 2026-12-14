import sand3d as s3d

LENGTH = 500.0
SIDE = 100.0
WALL = 2.0
PLATE_HEIGHT = 75.0
END_RADIUS = 5.0
HOLE_RADIUS = 22.5
HOLE_X = 407.5

trough = s3d.box("Trough", LENGTH, SIDE, SIDE)
interior = s3d.at(s3d.box("Interior", LENGTH - 2 * WALL, SIDE - 2 * WALL, SIDE - 2 * WALL), z=WALL)
s3d.cut(trough, interior)
opening = s3d.at(s3d.box("Opening", LENGTH + WALL, WALL * 2, SIDE + WALL), y=SIDE / 2, z=0)
s3d.cut(trough, opening)
plate = s3d.at(s3d.box("BackPlate", LENGTH, WALL, PLATE_HEIGHT), y=SIDE / 2 - WALL / 2, z=SIDE)
s3d.join(trough, plate)
s3d.hole(trough, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_X - LENGTH / 2, -SIDE / 2, SIDE / 2), normal=(0, 1, 0), up=(0, 0, 1)))
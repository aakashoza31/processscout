import sand3d as s3d

OUTER_WIDTH = 28.0
OUTER_LENGTH = 50.0
OUTER_HEIGHT = 28.0
WALL_THICKNESS = 3.0
RAIL_WIDTH = 8.0
CAVITY_WIDTH = OUTER_WIDTH - 2.0 * RAIL_WIDTH
CAVITY_HEIGHT = OUTER_HEIGHT - 2.0 * WALL_THICKNESS
HOLE_RADIUS = 1.5
HOLE_DIAMETER = 2.0 * HOLE_RADIUS

body = s3d.box("body", OUTER_WIDTH, OUTER_LENGTH, OUTER_HEIGHT)
s3d.cut(body, s3d.at(s3d.box("cavity", CAVITY_WIDTH, OUTER_LENGTH + 4.0, CAVITY_HEIGHT), x=0, y=0, z=WALL_THICKNESS))
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)).move(y=-25.0 + 25.0, z=23.0), s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)).move(y=-25.0 + 36.0, z=12.0)])
import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 50.0
THICKNESS = 12.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 40.0
POCKET_OFFSET_X = 5.0
POCKET_OFFSET_Y = 5.0
POCKET_DEPTH = 5.0
BASE_FILLET = 2.0
HOLE_DIAMETER = 3.2
HOLE_SPACING = 30.0

body = s3d.extrude("SensorMount", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.fillet(body, BASE_FILLET, edges="bottom")
pocket_x = -OUTER_WIDTH / 2 + POCKET_OFFSET_X + POCKET_WIDTH / 2
pocket_y = -OUTER_HEIGHT / 2 + POCKET_OFFSET_Y + POCKET_HEIGHT / 2
pocket = s3d.at(s3d.box("pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH), x=pocket_x, y=pocket_y)
s3d.cut(body, pocket)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).turn(rx=90), depth=OUTER_HEIGHT + 2 * THICKNESS)
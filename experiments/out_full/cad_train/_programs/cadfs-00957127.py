import sand3d as s3d
WIDTH = 9.4
HEIGHT = 13.0
WALL = 0.8
BODY_DEPTH = 20.0
FLANGE_THICKNESS = 2.0
FLANGE_OVERHANG = 2.2
START_OFFSET = 25.0
INNER_WIDTH = WIDTH - 2 * WALL
INNER_HEIGHT = HEIGHT - 2 * WALL
FLANGE_WIDTH = WIDTH + 2 * FLANGE_OVERHANG
FLANGE_HEIGHT = HEIGHT + 2 * FLANGE_OVERHANG
body = s3d.extrude("Hollow body", s3d.rect(WIDTH, HEIGHT), BODY_DEPTH)
body_tool = s3d.at(s3d.extrude("Body opening tool", s3d.rect(INNER_WIDTH, INNER_HEIGHT), BODY_DEPTH), z=0)
s3d.cut(body, body_tool)
flange = s3d.at(s3d.extrude("Flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT), FLANGE_THICKNESS), z=BODY_DEPTH)
flange_tool = s3d.at(s3d.extrude("Flange opening tool", s3d.rect(INNER_WIDTH, INNER_HEIGHT), FLANGE_THICKNESS), z=BODY_DEPTH)
s3d.cut(flange, flange_tool)
s3d.transform(body, x=-WIDTH / 2, y=0)
s3d.transform(flange, x=-WIDTH / 2, y=0)

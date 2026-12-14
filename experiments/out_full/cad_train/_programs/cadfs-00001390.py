import sand3d as s3d

WIDTH = 600.0
HEIGHT = 1350.0
FRONT_DEPTH = 300.0
DEEP_DEPTH = 600.0
LEG_WIDTH = 25.0
TOP_BEAM_HEIGHT = 25.0
SHELF_BOTTOM = 1075.0
SHELF_HEIGHT = 25.0

left_wall = s3d.at(s3d.box("LeftWall", LEG_WIDTH, HEIGHT, DEEP_DEPTH), x=-WIDTH / 2 + LEG_WIDTH / 2, y=HEIGHT / 2)
right_wall = s3d.at(s3d.box("RightWall", LEG_WIDTH, HEIGHT, DEEP_DEPTH), x=WIDTH / 2 - LEG_WIDTH / 2, y=HEIGHT / 2)
top_beam = s3d.at(s3d.box("TopBeam", WIDTH, TOP_BEAM_HEIGHT, FRONT_DEPTH), y=HEIGHT - TOP_BEAM_HEIGHT / 2)
shelf = s3d.at(s3d.box("Shelf", WIDTH, SHELF_HEIGHT, DEEP_DEPTH), y=SHELF_BOTTOM + SHELF_HEIGHT / 2)
s3d.join(left_wall, right_wall, top_beam, shelf)
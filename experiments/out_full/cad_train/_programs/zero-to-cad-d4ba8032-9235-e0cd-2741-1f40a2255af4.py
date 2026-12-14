import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0
CHAMFER_SIZE = 0.8

HALF_LENGTH = OUTER_LENGTH / 2
HALF_WIDTH = OUTER_WIDTH / 2
INNER_X = HALF_LENGTH - WALL_THICKNESS
INNER_Y = HALF_WIDTH - WALL_THICKNESS
RIB_OFFSET_X = HALF_LENGTH - WALL_THICKNESS - RIB_THICKNESS / 2

positive_x_wall = s3d.extrude("PositiveXWall", s3d.poly([(INNER_X, -HALF_WIDTH), (HALF_LENGTH - CHAMFER_SIZE, -HALF_WIDTH), s3d.arc(center=(HALF_LENGTH - CHAMFER_SIZE, -HALF_WIDTH + CHAMFER_SIZE), r=CHAMFER_SIZE, start=-90, end=0), (HALF_LENGTH, HALF_WIDTH - CHAMFER_SIZE), s3d.arc(center=(HALF_LENGTH - CHAMFER_SIZE, HALF_WIDTH - CHAMFER_SIZE), r=CHAMFER_SIZE, start=0, end=90), (INNER_X, HALF_WIDTH)]), OUTER_HEIGHT)
negative_x_wall = s3d.extrude("NegativeXWall", s3d.rect(WALL_THICKNESS, OUTER_WIDTH), OUTER_HEIGHT)
negative_x_wall = s3d.at(negative_x_wall, x=-HALF_LENGTH + WALL_THICKNESS / 2)
negative_y_wall = s3d.extrude("NegativeYWall", s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS), OUTER_HEIGHT)
negative_y_wall = s3d.at(negative_y_wall, y=-HALF_WIDTH + WALL_THICKNESS / 2)
positive_y_wall = s3d.extrude("PositiveYWall", s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS), OUTER_HEIGHT)
positive_y_wall = s3d.at(positive_y_wall, y=HALF_WIDTH - WALL_THICKNESS / 2)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, POCKET_WIDTH), RIB_HEIGHT), on=s3d.grid(2, 1, 2 * RIB_OFFSET_X), z=WALL_THICKNESS)
frame = s3d.join(positive_x_wall, negative_x_wall, negative_y_wall, positive_y_wall, ribs)
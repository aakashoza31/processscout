import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.5
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
FILLET_RADIUS = 1.0

back_wall = s3d.at(s3d.box("BackWall", OUTER_LENGTH, WALL_THICKNESS, OUTER_HEIGHT), y=-OUTER_WIDTH / 2 + WALL_THICKNESS / 2)
front_wall = s3d.at(s3d.box("FrontWall", OUTER_LENGTH, WALL_THICKNESS, OUTER_HEIGHT), y=OUTER_WIDTH / 2 - WALL_THICKNESS / 2)
left_wall = s3d.at(s3d.box("LeftWall", WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), x=-OUTER_LENGTH / 2 + WALL_THICKNESS / 2)
right_wall = s3d.at(s3d.box("RightWall", WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT), x=OUTER_LENGTH / 2 - WALL_THICKNESS / 2)
front_rib = s3d.at(s3d.box("FrontRib", RIB_THICKNESS, RIB_WIDTH, OUTER_HEIGHT), y=OUTER_WIDTH / 2 + RIB_WIDTH / 2)
result = s3d.join(back_wall, front_wall, left_wall, right_wall, front_rib)
s3d.chamfer(result, FILLET_RADIUS, angle=30)

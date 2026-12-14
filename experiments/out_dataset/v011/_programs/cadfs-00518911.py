import sand3d as s3d
OUTER_WIDTH = 30.0
OUTER_LENGTH = 91.0
FLOOR_THICKNESS = 2.0
WALL_THICKNESS = 3.0
SIDE_WALL_HEIGHT = 20.0
BACK_WALL_HEIGHT = 32.0
HOLE_RADIUS = 2.0
HOLE_OFFSET_X = 20.0
HOLE_HEIGHT = 30.0

part = s3d.box("tray", OUTER_WIDTH, OUTER_LENGTH, FLOOR_THICKNESS)
left_wall = s3d.at(s3d.box("side wall", WALL_THICKNESS, OUTER_LENGTH, SIDE_WALL_HEIGHT), x=-OUTER_WIDTH/2+WALL_THICKNESS/2, z=FLOOR_THICKNESS)
right_wall = s3d.at(s3d.box("side wall", WALL_THICKNESS, OUTER_LENGTH, SIDE_WALL_HEIGHT), x=OUTER_WIDTH/2-WALL_THICKNESS/2, z=FLOOR_THICKNESS)
back_wall = s3d.at(s3d.box("back wall", OUTER_WIDTH, WALL_THICKNESS, BACK_WALL_HEIGHT), y=OUTER_LENGTH/2-WALL_THICKNESS/2, z=FLOOR_THICKNESS)
s3d.join(part, left_wall, right_wall, back_wall)
hole_tool = s3d.cylinder("hole tool", 2*HOLE_RADIUS, WALL_THICKNESS+4)
hole_tool = s3d.at(hole_tool, x=-HOLE_OFFSET_X, y=OUTER_LENGTH/2-WALL_THICKNESS/2, z=FLOOR_THICKNESS+HOLE_HEIGHT, rx=90)
hole_tools = s3d.at(hole_tool, on=s3d.grid(2, 1, 2*HOLE_OFFSET_X))
s3d.cut(part, hole_tools)
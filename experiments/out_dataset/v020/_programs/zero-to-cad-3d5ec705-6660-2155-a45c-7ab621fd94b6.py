import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
WALL_THICKNESS = 5.0
FRAME_HEIGHT = 12.0
HOLE_DIAMETER = 3.0
EDGE_MARGIN = 6.0
HOLE_SPACING_X = 20.0
HOLE_ROW_OFFSET = 10.0
CHAMFER_DISTANCE = 0.5
FILLET_BOTTOM = 1.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_BOTTOM), BASE_THICKNESS)
left_x = -BASE_LENGTH / 2 + WALL_THICKNESS / 2
right_x = BASE_LENGTH / 2 - WALL_THICKNESS / 2
back_y = BASE_WIDTH / 2 - WALL_THICKNESS / 2
wall_z = BASE_THICKNESS
left_wall = s3d.at(s3d.box("Left wall", WALL_THICKNESS, BASE_WIDTH, FRAME_HEIGHT), x=left_x, z=wall_z)
right_wall = s3d.at(s3d.box("Right wall", WALL_THICKNESS, BASE_WIDTH, FRAME_HEIGHT), x=right_x, z=wall_z)
back_wall = s3d.at(s3d.box("Back wall", BASE_LENGTH - 2 * WALL_THICKNESS, WALL_THICKNESS, FRAME_HEIGHT), y=back_y, z=wall_z)
s3d.join(base, left_wall, right_wall, back_wall)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
hole_y_first = -BASE_WIDTH / 2 + EDGE_MARGIN + HOLE_ROW_OFFSET
hole_y_second = hole_y_first + HOLE_SPACING_X
s3d.hole(base, HOLE_DIAMETER, on=[(-30.0, hole_y_first), (-10.0, hole_y_first), (10.0, hole_y_first), (30.0, hole_y_first), (-20.0, hole_y_second), (0.0, hole_y_second), (20.0, hole_y_second)])
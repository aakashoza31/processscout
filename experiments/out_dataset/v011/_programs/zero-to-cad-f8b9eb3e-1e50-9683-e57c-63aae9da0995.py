import sand3d as s3d

LEG_THICKNESS = 10.0
VERTICAL_LEG_LENGTH = 60.0
HORIZONTAL_LEG_LENGTH = 80.0
EXTRUDE_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 4.0
CHAMFER_DISTANCE = 1.0

body = s3d.loft("LBracket",
    s3d.at(s3d.rect(LEG_THICKNESS, VERTICAL_LEG_LENGTH), z=0),
    s3d.at(s3d.rect(HORIZONTAL_LEG_LENGTH, LEG_THICKNESS), z=EXTRUDE_HEIGHT))
pocket_center_y = -VERTICAL_LEG_LENGTH / 2 + POCKET_HEIGHT / 2
pocket_tool = s3d.at(s3d.extrude("pocket tool", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH), y=pocket_center_y, z=EXTRUDE_HEIGHT-POCKET_DEPTH)
body = s3d.cut(body, pocket_tool)
s3d.hole(body, HOLE_DIAMETER, depth=EXTRUDE_HEIGHT + POCKET_DEPTH + CHAMFER_DISTANCE, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=pocket_center_y, z=EXTRUDE_HEIGHT))
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30, edges="end")
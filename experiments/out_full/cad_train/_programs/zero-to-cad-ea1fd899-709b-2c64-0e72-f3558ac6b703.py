import sand3d as s3d

OVERALL_WIDTH = 70.0
OVERALL_HEIGHT = 30.0
THICKNESS = 10.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

frame = s3d.box("frame", OVERALL_WIDTH, OVERALL_HEIGHT, THICKNESS)
s3d.fillet(frame, FILLET_RADIUS, edges="top")
opening = s3d.at(s3d.box("opening", OVERALL_WIDTH - WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS, THICKNESS + 0.02), x=WALL_THICKNESS / 2)
s3d.cut(frame, opening)
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="side")
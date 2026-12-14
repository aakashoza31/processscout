import sand3d as s3d

OUTER_SIZE = 80.0
HEIGHT = 30.0
SHELL_THICKNESS = 3.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 15.0
INSERT_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 8.0
HOLE_SPACING = 30.0
HOLES_X = 2
HOLES_Y = 2
CHAMFER_DISTANCE = 1.0

body = s3d.box("Body", OUTER_SIZE, OUTER_SIZE, HEIGHT)
cavity_width = OUTER_SIZE - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.box("Cavity cutter", cavity_width, cavity_width, HEIGHT), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
pocket_cutter_depth = POCKET_DEPTH + SHELL_THICKNESS
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_WIDTH, pocket_cutter_depth), z=-(POCKET_DEPTH / 2 + SHELL_THICKNESS))
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")
side_frame = s3d.Frame((OUTER_SIZE / 2, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
side_holes = s3d.grid(HOLES_Y, 1, HOLE_SPACING, on=side_frame)
s3d.hole(body, INSERT_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=side_holes)

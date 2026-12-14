import sand3d as s3d

U_WIDTH = 80.0
LEG_HEIGHT = 60.0
BASE_THICKNESS = 20.0
WALL_THICKNESS = 1.5
CHANNEL_DEPTH = 30.0
CENTRAL_HOLE_DIA = 10.0
SCREW_HOLE_DIA = 4.0
CHAMFER_LEN = 0.8
RIB_DEPTH = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 12.0

TOTAL_HEIGHT = BASE_THICKNESS + LEG_HEIGHT
INNER_WIDTH = U_WIDTH - 2 * WALL_THICKNESS
CAVITY_DEPTH = CHANNEL_DEPTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = TOTAL_HEIGHT - 2 * WALL_THICKNESS

body = s3d.box("Hollow channel", U_WIDTH, CHANNEL_DEPTH, TOTAL_HEIGHT)
cavity = s3d.at(s3d.box("cavity", INNER_WIDTH, CAVITY_DEPTH, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_LEN, edges="side")

left_rib = s3d.at(s3d.box("left rib cutter", RIB_DEPTH, RIB_HEIGHT, RIB_SPACING), x=-U_WIDTH / 2 + RIB_DEPTH / 2, z=TOTAL_HEIGHT / 2 - RIB_SPACING / 2)
right_rib = s3d.at(s3d.box("right rib cutter", RIB_DEPTH, RIB_HEIGHT, RIB_SPACING), x=U_WIDTH / 2 - RIB_DEPTH / 2, z=TOTAL_HEIGHT / 2 - RIB_SPACING / 2)
s3d.cut(body, left_rib, right_rib)

front = s3d.Frame((0, -CHANNEL_DEPTH / 2, TOTAL_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(body, CENTRAL_HOLE_DIA, on=front)
s3d.hole(body, SCREW_HOLE_DIA, on=[front.move(x=-U_WIDTH / 2 + WALL_THICKNESS / 2), front, front.move(x=U_WIDTH / 2 - WALL_THICKNESS / 2)])
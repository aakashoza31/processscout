import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 60.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RECT_EXTENSION_X = 10.0
RECT_EXTENSION_Y = 5.0

body = s3d.cylinder("ParametricShell", OUTER_DIAMETER, TUBE_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=TUBE_LENGTH)
s3d.join(body, rib)
hole_frames = s3d.ring(4, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2).turn(ry=90).move(z=TUBE_LENGTH / 2)
s3d.hole(body, HOLE_DIAMETER, depth=TUBE_LENGTH * 0.6, on=hole_frames)
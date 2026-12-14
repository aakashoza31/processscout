import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 70.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 10.0
HOLE_SPACING = 30.0

body = s3d.cylinder("body", OUTER_DIAMETER, HEIGHT)
rib = s3d.at(s3d.tube("rib", OUTER_DIAMETER + 2 * RIB_THICKNESS, OUTER_DIAMETER, RIB_HEIGHT), z=HEIGHT - RIB_HEIGHT)
s3d.join(body, rib)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
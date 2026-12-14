import sand3d as s3d
OUTER_DIAMETER = 80
HEIGHT = 30
WALL_THICKNESS = 2
RIB_THICKNESS = 4
RIB_HEIGHT = 20
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5
HOLE_SPACING = 30

body = s3d.cylinder("Hollow cylindrical part", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, HOLE_SPACING / 2))
s3d.chamfer(body, CHAMFER_DIST, edges="bottom")
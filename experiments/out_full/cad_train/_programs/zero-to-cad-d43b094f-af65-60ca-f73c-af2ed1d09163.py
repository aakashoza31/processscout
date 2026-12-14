import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
LIP_HEIGHT = 5.0
LIP_EXTENSION = 3.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 15.0
HOLE_COLUMNS = 3
HOLE_ROWS = 3
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_center_radius = inner_radius - RIB_THICKNESS / 2 - 2

body = s3d.at(s3d.cylinder("cap", CAP_OUTER_DIAMETER, CAP_HEIGHT), z=4)
lip = s3d.at(s3d.cylinder("lip", CAP_OUTER_DIAMETER + 2 * LIP_EXTENSION, LIP_HEIGHT), z=4)
s3d.join(body, lip)
cavity = s3d.at(s3d.extrude("cavity", s3d.circle(2 * inner_radius), CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS + 4)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=-RIB_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.ring(6, rib_center_radius))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30)
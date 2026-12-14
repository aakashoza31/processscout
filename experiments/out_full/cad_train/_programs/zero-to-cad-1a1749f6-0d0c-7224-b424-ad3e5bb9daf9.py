import sand3d as s3d
OUTER_DIAMETER = 80.0
CAP_THICKNESS = 12.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_PITCH = 15.0
CHAMFER_SIZE = 1.0
CLEARANCE = 0.5

outer = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
inner = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_THICKNESS - 2 * WALL_THICKNESS)
s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, CAP_THICKNESS)
s3d.at(rib, x=OUTER_DIAMETER / 2 + RIB_WIDTH / 2)
s3d.chamfer(rib, CHAMFER_SIZE, edges="side")
s3d.join(outer, rib)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
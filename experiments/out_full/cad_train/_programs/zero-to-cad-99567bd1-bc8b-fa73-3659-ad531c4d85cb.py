import sand3d as s3d

OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIDGE_HEIGHT = 3.0
RIDGE_THICKNESS = 2.0
RIDGE_POSITION = 5.0
SET_SCREW_DIA = 4.0
COUNTERBORE_DIA = 8.0
COUNTERBORE_DEPTH = 4.0
BEVEL_CHAMFER = 1.0
SIDE_POCKET_WIDTH = 15.0
SIDE_POCKET_HEIGHT = 10.0
SIDE_POCKET_DEPTH = 6.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0

inner_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS
cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
part = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Interior cavity", inner_radius * 2, cavity_height), z=WALL_THICKNESS)
s3d.cut(part, cavity)
ridge_z = CAP_HEIGHT - RIDGE_POSITION - RIDGE_HEIGHT
ridge = s3d.at(s3d.cylinder("Internal ridge", (inner_radius + RIDGE_THICKNESS) * 2, RIDGE_HEIGHT), z=ridge_z)
s3d.join(part, ridge)
s3d.hole(part, SET_SCREW_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.chamfer(part, BEVEL_CHAMFER, edges="top", angle=30)
rib_x = OUTER_DIAMETER / 2 - RIB_THICKNESS / 2 - 0.5
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=rib_x, z=(CAP_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(part, rib)
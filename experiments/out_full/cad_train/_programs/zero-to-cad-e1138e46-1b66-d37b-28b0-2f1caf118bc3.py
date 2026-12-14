import sand3d as s3d
OUTER_DIAMETER = 80
INNER_DIAMETER = 70
CAP_HEIGHT = 30
WALL_THICKNESS = 5
BASE_THICKNESS = 4
VENT_WIDTH = 6
VENT_HEIGHT = 20
RIDGE_HEIGHT = 3
RIDGE_WIDTH = 2
CHAMFER_DIST = 1
body = s3d.cylinder("cap body", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.cylinder("cavity tool", INNER_DIAMETER, CAP_HEIGHT - BASE_THICKNESS)
s3d.cut(body, cavity)
vent_depth = WALL_THICKNESS * 1.5
vent_center_x = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 + vent_depth / 2
vent = s3d.at(s3d.box("vent tool", vent_depth, VENT_WIDTH, VENT_HEIGHT), x=vent_center_x, z=BASE_THICKNESS)
s3d.cut(body, vent)
ridge_outer = s3d.at(s3d.cylinder("ridge outer", OUTER_DIAMETER + RIDGE_WIDTH * 2, RIDGE_HEIGHT), z=CAP_HEIGHT - RIDGE_HEIGHT)
ridge_inner = s3d.at(s3d.cylinder("ridge inner tool", OUTER_DIAMETER, RIDGE_HEIGHT + 0.1), z=CAP_HEIGHT - RIDGE_HEIGHT)
s3d.cut(ridge_outer, ridge_inner)
s3d.join(body, ridge_outer)
s3d.chamfer(body, CHAMFER_DIST, angle=45)
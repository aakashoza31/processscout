import sand3d as s3d

OUTER_DIA = 80.0
WALL_THK = 4.0
CAP_H = 30.0
RIDGE_HEIGHT = 2.0
RIDGE_WIDTH = 1.5
RIDGE_POS = CAP_H * 0.8
BLIND_HOLE_DIA = 20.0
BLIND_HOLE_DEPTH = 12.0
O_RING_GROOVE_WIDTH = 2.0
O_RING_GROOVE_DEPTH = 1.0
O_RING_POS = CAP_H * 0.9
CHAMFER_DIM = 0.5
VENT_WIDTH = 10.0
VENT_HEIGHT = 5.0
VENT_DEPTH = WALL_THK + RIDGE_WIDTH + 0.2

outer_radius = OUTER_DIA / 2.0
inner_radius = outer_radius - WALL_THK
base = s3d.tube("base", OUTER_DIA, inner_radius * 2, CAP_H)
ridge = s3d.tube("ridge", OUTER_DIA + RIDGE_WIDTH * 2, OUTER_DIA, RIDGE_HEIGHT)
s3d.at(ridge, z=RIDGE_POS)
s3d.join(base, ridge)
s3d.chamfer(base, CHAMFER_DIM, angle=1.0)
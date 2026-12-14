import sand3d as s3d

DISC_RADIUS = 62.7
DISC_DEPTH = 25.4
REINFORCEMENT_DEPTH = 25.4
QUAD_X_LEFT = -41.48
QUAD_X_RIGHT = 47.64
QUAD_Y_TOP_LEFT = 33.77
QUAD_Y_TOP_RIGHT = 35.17
QUAD_Y_BOTTOM = -22.84

disc = s3d.cylinder("Circular extrusion", DISC_RADIUS * 2, DISC_DEPTH)
reinforcement = s3d.extrude("Quadrilateral extrusion", s3d.poly([(QUAD_X_LEFT, QUAD_Y_TOP_LEFT), (QUAD_X_LEFT, QUAD_Y_BOTTOM), (QUAD_X_RIGHT, QUAD_Y_BOTTOM), (QUAD_X_RIGHT, QUAD_Y_TOP_RIGHT)]), REINFORCEMENT_DEPTH, on=s3d.Frame((0, 0, DISC_DEPTH)))
s3d.join(disc, reinforcement)
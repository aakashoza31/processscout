import sand3d as s3d

SIDE = 30
LOWER_HEIGHT = 15
RIDGE_DEPTH = 10

lower = s3d.extrude("Lower extrusion", s3d.poly([(-SIDE / 2, -SIDE / 2), (SIDE / 2, -SIDE / 2), (SIDE * 1 / 4, 0), (-SIDE * 1 / 4, 0)]), SIDE, both=True)
ridge = s3d.extrude("Raised triangular extrusion", s3d.poly([(-SIDE / 4, 0), (SIDE / 4, 0), (0, SIDE / 2)]), RIDGE_DEPTH, both=True)
s3d.join(lower, ridge)
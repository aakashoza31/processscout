import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
PULLEY_WIDTH = 12.0
BORE_RADIUS = 8.0
FILLET_RADIUS = 1.0
V_ANGLE = 40.0
V_DEPTH = 4.0
HONEYCELL_DIAMETER = 6.0
WALL_THICKNESS = 2.0
base = s3d.cylinder("Pulley", 2 * OUTER_RADIUS, PULLEY_WIDTH)
s3d.hole(base, 2 * BORE_RADIUS)
groove = s3d.extrude("V groove cutter", s3d.poly([(-PULLEY_WIDTH / 2, OUTER_RADIUS), (0, OUTER_RADIUS - V_DEPTH), (PULLEY_WIDTH / 2, OUTER_RADIUS)]), PULLEY_WIDTH)
groove = s3d.transform(groove, ry=90)
s3d.cut(base, groove)
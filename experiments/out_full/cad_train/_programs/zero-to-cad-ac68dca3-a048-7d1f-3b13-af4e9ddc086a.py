import sand3d as s3d
OUTER_DIA = 30.0
INNER_DIA = 10.0
COLLAR_THICKNESS = 12.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 2.0
HOLE_DIA = 4.0
HOLE_OFFSET_RADIUS = (INNER_DIA / 2 + OUTER_DIA / 2) / 2.0
FILLET_RADIUS = 0.2
CHAMFER_DIST = 0.3
collar = s3d.tube("Collar", OUTER_DIA, INNER_DIA, COLLAR_THICKNESS)
groove_cutter = s3d.at(s3d.cylinder("Groove cutter", INNER_DIA + 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=(COLLAR_THICKNESS - GROOVE_WIDTH) / 2)
s3d.cut(collar, groove_cutter)
s3d.chamfer(collar, CHAMFER_DIST, edges="top bottom")
s3d.soften(collar, FILLET_RADIUS, angle=30)
s3d.hole(collar, HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
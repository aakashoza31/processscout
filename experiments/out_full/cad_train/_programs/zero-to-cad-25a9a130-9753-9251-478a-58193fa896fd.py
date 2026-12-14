import sand3d as s3d

NUT_FLAT_TO_FLAT = 30.0
NUT_THICKNESS = 12.0
WALL_THICKNESS = 1.5
CENTRAL_HOLE_DIA = 8.0
CHAMFER_DIST = 0.8
LOCK_HOLE_DIA = 3.0
LOCK_HOLE_RADIUS = 12.0

outer = s3d.extrude("Nut", s3d.polygon(6, NUT_FLAT_TO_FLAT), NUT_THICKNESS)
inner = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, NUT_FLAT_TO_FLAT - 2 * WALL_THICKNESS), NUT_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DIST, edges="side")
s3d.hole(outer, CENTRAL_HOLE_DIA)
s3d.hole(outer, LOCK_HOLE_DIA, on=s3d.ring(6, LOCK_HOLE_RADIUS))
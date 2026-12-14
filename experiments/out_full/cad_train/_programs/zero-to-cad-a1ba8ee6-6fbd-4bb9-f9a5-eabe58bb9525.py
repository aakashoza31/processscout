import sand3d as s3d

FLANGE_THICKNESS = 5.0
FLANGE_RADIUS = 25.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 30.0
CHAMFER_DIST = 1.0

flange = s3d.cylinder("Outlet flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET / 2))
s3d.chamfer(flange, CHAMFER_DIST, edges="top", angle=30)
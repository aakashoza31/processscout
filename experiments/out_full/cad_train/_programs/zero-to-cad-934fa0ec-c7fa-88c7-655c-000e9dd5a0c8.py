import sand3d as s3d

FLANGE_SIZE = 80
FLANGE_THICKNESS = 10
CHAMFER_DIST = 2

plate = s3d.box("Base", FLANGE_SIZE, FLANGE_SIZE, FLANGE_THICKNESS)
edge = s3d.sweep("SweepProfile", s3d.poly([(0, 0), (CHAMFER_DIST, 0), (0, CHAMFER_DIST)]), s3d.polyline if False else s3d.spline([(-FLANGE_SIZE / 2, -FLANGE_SIZE / 2, FLANGE_THICKNESS), (FLANGE_SIZE / 2, -FLANGE_SIZE / 2, FLANGE_THICKNESS)]))
s3d.join(plate, edge)
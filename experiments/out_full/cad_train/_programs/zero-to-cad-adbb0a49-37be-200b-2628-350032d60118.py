import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 10
CHAMFER_SIZE = 2
HOLE_DIAMETER = 4
HOLE_PATTERN_RADIUS = 30
MOUNTING_HOLE_DIAMETER = 6
HOLE_COUNT = 8

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top bottom", angle=45)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
mounts = [(-20, -20), (20, -20), (20, 20), (-20, 20)]
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=mounts)
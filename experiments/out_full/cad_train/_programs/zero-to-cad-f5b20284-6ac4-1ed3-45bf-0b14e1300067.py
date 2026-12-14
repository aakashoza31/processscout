import sand3d as s3d

CYLINDER_RADIUS = 30.0
CYLINDER_HEIGHT = 80.0
WALL_THICKNESS = 5.0
HOLE_OFFSET = CYLINDER_RADIUS - WALL_THICKNESS - 2.0
NUM_HOLES = 6
HOLE_SIZE = 8.0
CHAMFER_DIST = 0.8

part = s3d.cylinder("Part", CYLINDER_RADIUS * 2, CYLINDER_HEIGHT)
half_hole = HOLE_SIZE / 2
hole_profile = s3d.poly([
    (-half_hole + CHAMFER_DIST, -half_hole),
    ( half_hole - CHAMFER_DIST, -half_hole),
    ( half_hole, -half_hole + CHAMFER_DIST),
    ( half_hole, half_hole - CHAMFER_DIST),
    ( half_hole - CHAMFER_DIST, half_hole),
    (-half_hole + CHAMFER_DIST, half_hole),
    (-half_hole, half_hole - CHAMFER_DIST),
    (-half_hole, -half_hole + CHAMFER_DIST),
])
cutter = s3d.extrude("Hole cutter", hole_profile, CYLINDER_HEIGHT * 1.2)
cutter = s3d.at(cutter, z=-CYLINDER_HEIGHT * 0.1, rz=45)
hole_frames = s3d.ring(NUM_HOLES, HOLE_OFFSET, start=45)
s3d.cut(part, s3d.at(cutter, on=hole_frames))
import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 50.0
LENGTH = 30.0
RIDGE_RADIAL = 3.0
RIDGE_WIDTH = 2.0
DIMPLE_DIA = 10.0
DIMPLE_DEPTH = 2.0
SPLIT_GAP = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 4
CHAMFER_DIST = 0.5
WALL_THICK = (OUTER_DIA - INNER_DIA) / 2.0

part = s3d.tube("part", OUTER_DIA, INNER_DIA, LENGTH)
ridge = s3d.at(s3d.cylinder("ridge", INNER_DIA + 2.0 * RIDGE_RADIAL, RIDGE_WIDTH), z=LENGTH - RIDGE_WIDTH)
s3d.join(part, ridge)
s3d.hole(part, DIMPLE_DIA, depth=DIMPLE_DEPTH, on=s3d.Frame((0, 0, LENGTH)))
slot = s3d.at(s3d.box("slot", SPLIT_GAP, LENGTH, OUTER_DIA), x=OUTER_DIA / 2.0 - SPLIT_GAP / 2.0, z=-LENGTH / 2.0)
s3d.cut(part, slot)
hole_frames = s3d.ring(MOUNT_HOLE_COUNT, INNER_DIA / 2.0 + WALL_THICK / 2.0).move(z=LENGTH / 2.0)
s3d.hole(part, MOUNT_HOLE_DIA, depth=LENGTH / 2.0, on=hole_frames)
s3d.chamfer(part, CHAMFER_DIST, angle=30)
s3d.at(part, z=LENGTH / 2.0)
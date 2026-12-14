import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 30
INITIAL_THICKNESS = 8
WALL_THICKNESS = 1.5
POCKET_DIAMETER = 20
POCKET_DEPTH = 2.5
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_RADIUS = 35

plate = s3d.cylinder("Plate", OUTER_DIAMETER, INITIAL_THICKNESS)
slot = s3d.box("Slot cutter", OUTER_DIAMETER * 0.2, OUTER_DIAMETER * 0.8, INITIAL_THICKNESS + 2 * WALL_THICKNESS)
slot = s3d.at(slot, z=INITIAL_THICKNESS / 2 - (INITIAL_THICKNESS + 2 * WALL_THICKNESS) / 2)
s3d.cut(plate, slot)
center_cutter = s3d.cylinder("Center cutter", INNER_DIAMETER, INITIAL_THICKNESS + 2 * WALL_THICKNESS)
center_cutter = s3d.at(center_cutter, z=INITIAL_THICKNESS / 2 - (INITIAL_THICKNESS + 2 * WALL_THICKNESS) / 2)
s3d.cut(plate, center_cutter)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, depth=INITIAL_THICKNESS + 2 * WALL_THICKNESS, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=30)
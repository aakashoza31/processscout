import sand3d as s3d
OUTER_DIAMETER = 80
INNER_DIAMETER = 40
BLOCK_HEIGHT = 30
RIM_EXTRA_RADIUS = 5
RIM_HEIGHT = 5
CHAMFER_SIZE = 1
KEYWAY_WIDTH = 6
KEYWAY_DEPTH = 12
MOUNT_HOLE_DIAMETER = 8
MOUNT_HOLE_OFFSET = 20
base_radius = OUTER_DIAMETER / 2
rim_radius = base_radius + RIM_EXTRA_RADIUS
total_height = BLOCK_HEIGHT + RIM_HEIGHT
cutter_depth = total_height + 2 * CHAMFER_SIZE
part = s3d.cylinder("Part", OUTER_DIAMETER, BLOCK_HEIGHT)
rim = s3d.at(s3d.cylinder("Rim", rim_radius * 2, RIM_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(part, rim)
s3d.hole(part, INNER_DIAMETER, depth=cutter_depth)
s3d.hole(part, MOUNT_HOLE_DIAMETER, depth=cutter_depth, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0)])
keyway = s3d.box("Keyway cutter", BLOCK_HEIGHT, KEYWAY_DEPTH, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=base_radius + KEYWAY_DEPTH / 2, y=0, z=BLOCK_HEIGHT / 2 - KEYWAY_WIDTH / 2)
s3d.cut(part, keyway)
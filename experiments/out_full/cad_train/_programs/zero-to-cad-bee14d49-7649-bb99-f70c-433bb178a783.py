import sand3d as s3d

BLOCK_LENGTH = 80.0
OUTER_RADIUS = 20.0
FRONT_CHAMFER = 2.0
RAIL_DEPTH = 5.0
RAIL_WIDTH = 6.0
MOUNT_HOLE_DIAMETER = 4.0
HOLE_OFFSET = OUTER_RADIUS - 5.0

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, BLOCK_LENGTH)
s3d.chamfer(part, FRONT_CHAMFER, edges="bottom")
slots = s3d.at(s3d.box("rail slot", RAIL_DEPTH, 2 * OUTER_RADIUS, RAIL_WIDTH), x=OUTER_RADIUS - RAIL_DEPTH / 2, z=BLOCK_LENGTH / 2 - RAIL_WIDTH / 2)
other_slot = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(part, slots, other_slot)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
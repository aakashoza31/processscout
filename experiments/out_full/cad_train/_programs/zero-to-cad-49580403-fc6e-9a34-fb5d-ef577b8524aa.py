import sand3d as s3d

OUTER_DIAMETER = 60.0
BLOCK_LENGTH = 40.0
BEARING_DIAMETER = 30.0
OIL_POCKET_OUTER_RADIUS = 22.0
OIL_POCKET_INNER_RADIUS = 18.0
OIL_POCKET_DEPTH = 10.0
CHAMFER_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 20.0
BEARING_INNER_CLEARANCE = 13.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_POSITION_Z = 15.0

body = s3d.tube("body", OUTER_DIAMETER, BEARING_DIAMETER, BLOCK_LENGTH)
pocket_profile = s3d.circle(OIL_POCKET_OUTER_RADIUS * 2)
island_profile = s3d.circle(OIL_POCKET_INNER_RADIUS * 2)
pocket = s3d.extrude("oil pocket", pocket_profile, OIL_POCKET_DEPTH)
pocket = s3d.at(pocket, z=BLOCK_LENGTH - OIL_POCKET_DEPTH)
s3d.cut(body, pocket)
island = s3d.extrude("oil pocket island", island_profile, OIL_POCKET_DEPTH)
island = s3d.at(island, z=BLOCK_LENGTH - OIL_POCKET_DEPTH)
s3d.join(body, island)
s3d.chamfer(body, CHAMFER_RADIUS, edges="top")
s3d.hole(body, BEARING_INNER_CLEARANCE, depth=BLOCK_LENGTH)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=BLOCK_LENGTH, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
rib_outer = s3d.cylinder("rib outer", OUTER_DIAMETER + 2 * RIB_THICKNESS, RIB_HEIGHT)
rib_inner = s3d.cylinder("rib inner", OUTER_DIAMETER, RIB_HEIGHT)
s3d.cut(rib_outer, rib_inner)
rib = s3d.at(rib_outer, z=RIB_POSITION_Z)
s3d.join(body, rib)
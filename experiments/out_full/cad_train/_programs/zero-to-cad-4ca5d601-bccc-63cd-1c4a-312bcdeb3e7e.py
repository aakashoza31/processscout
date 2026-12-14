import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 70.0
SHELL_THICKNESS = 5.0
COVER_HEIGHT = 30.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 20.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 5.0
LEAF_LENGTH = 12.0
LEAF_WIDTH = 6.0
LEAF_THICKNESS = 2.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_height = COVER_HEIGHT - 2 * SHELL_THICKNESS

cup = s3d.revolve("cup", [(0, 0), (outer_radius, 0), (outer_radius, COVER_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, COVER_HEIGHT), (inner_radius, COVER_HEIGHT), (inner_radius, SHELL_THICKNESS), (0, SHELL_THICKNESS)])
s3d.hole(cup, MOUNT_HOLE_DIAMETER, depth=SHELL_THICKNESS, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
rib = s3d.box("rib", outer_radius - inner_radius, RIB_THICKNESS, rib_height)
rib = s3d.at(rib, x=inner_radius + RIB_THICKNESS / 2, z=SHELL_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, 0))
s3d.join(cup, ribs)
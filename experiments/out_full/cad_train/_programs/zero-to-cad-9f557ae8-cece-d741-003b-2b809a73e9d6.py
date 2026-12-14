import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 10.0
BLOCK_HEIGHT = 30.0
RIB_HEIGHT = 8.0
RIB_EXTENSION = 12.0
CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 10.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
top_chamfer_inner_radius = inner_radius + CHAMFER
top_chamfer_outer_radius = outer_radius - CHAMFER
top_chamfer_height = BLOCK_HEIGHT - CHAMFER
rib_upper_height = BLOCK_HEIGHT / 2 + RIB_HEIGHT / 2
rib_lower_height = BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2

ring = s3d.revolve("parametric_ring", [
    (inner_radius, 0),
    (inner_radius, top_chamfer_height),
    (top_chamfer_inner_radius, BLOCK_HEIGHT),
    (top_chamfer_outer_radius, BLOCK_HEIGHT),
    (outer_radius, top_chamfer_height),
    (outer_radius, rib_upper_height),
    (outer_radius + RIB_EXTENSION, rib_lower_height),
    (outer_radius, 0),
])
ring = s3d.transform(ring, rx=-90)
import sand3d as s3d

OUTER_DIA = 80
INNER_DIA = 30
THICKNESS = 15
CENTRAL_HOLE_DIA = 12
COUNTERBORE_DIA = 20
COUNTERBORE_DEPTH = 6
GROOVE_WIDTH = 5
GROOVE_DEPTH = 4
MOUNT_HOLE_DIA = 8
MOUNT_HOLE_COUNT = 3
CHAMFER_SIZE = 0.8
RELIEF_WIDTH = 10
RELIEF_HEIGHT = 2
RELIEF_DEPTH = 3

outer_radius = OUTER_DIA / 2
groove_outer_radius = outer_radius - GROOVE_WIDTH
inner_radius = INNER_DIA / 2
ring = s3d.revolve("Ring", [(inner_radius + 3, 0), (outer_radius, 0), (outer_radius, THICKNESS), (groove_outer_radius, THICKNESS), (groove_outer_radius, THICKNESS - GROOVE_DEPTH), (inner_radius, THICKNESS - GROOVE_DEPTH), (inner_radius + 3, THICKNESS - GROOVE_DEPTH)])
s3d.hole(ring, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, outer_radius - GROOVE_WIDTH / 2), depth=THICKNESS)
post = s3d.at(s3d.cylinder("Centre", COUNTERBORE_DIA, THICKNESS + 1.5), z=0)
import sand3d as s3d

MANIFOLD_LENGTH = 80.0
MANIFOLD_WIDTH = 40.0
MANIFOLD_HEIGHT = 20.0
INLET_DIAMETER = 8.0
BRANCH_DIAMETER = 6.0
BRANCH_SPACING = 15.0
NUM_BRANCHES = 3
BLEND_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 5.0

SLOT_LENGTH = MANIFOLD_LENGTH / 2
SLOT_WIDTH = INLET_DIAMETER / 2
CHANNEL_DEPTH = MANIFOLD_HEIGHT - BLEND_RADIUS

manifold = s3d.extrude("manifold", s3d.rect(MANIFOLD_LENGTH, MANIFOLD_WIDTH), MANIFOLD_HEIGHT)
s3d.cut(manifold, s3d.extrude("inlet_slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), MANIFOLD_HEIGHT))

channel_z = MANIFOLD_HEIGHT - CHANNEL_DEPTH
inlet = s3d.at(s3d.cylinder("inlet_channel", INLET_DIAMETER, CHANNEL_DEPTH), z=channel_z)
s3d.cut(manifold, inlet)
branches = s3d.at(s3d.cylinder("branch_channel", BRANCH_DIAMETER, CHANNEL_DEPTH), on=s3d.grid(1, NUM_BRANCHES, 0, BRANCH_SPACING), y=0, z=channel_z)
s3d.cut(manifold, branches)

mounts = s3d.grid(2, 2, MANIFOLD_LENGTH - 2 * MOUNT_HOLE_OFFSET, MANIFOLD_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(manifold, MOUNT_HOLE_DIA, on=mounts)

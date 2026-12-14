import sand3d as s3d

LEG_LENGTH = 80
LEG_WIDTH = 30
LEG_THICKNESS = 20
CORNER_BEVEL = 5
GROOVE_RADIUS = 10
GROOVE_PITCH = 5
GROOVE_DEPTH = 3
GROOVE_PROFILE_RADIUS = 1.5
BLIND_HOLE_DIAMETER = 8
BLIND_HOLE_DEPTH = LEG_THICKNESS - 5
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 30
MOUNT_HOLE_OFFSET = 10
SLOT_WIDTH = 6
SLOT_LENGTH = 12

horizontal = s3d.extrude("horizontal leg", s3d.rect(LEG_LENGTH, LEG_WIDTH), LEG_THICKNESS)
vertical = s3d.extrude("vertical leg", s3d.rect(LEG_WIDTH, LEG_LENGTH), LEG_THICKNESS)
base = s3d.join(horizontal, vertical)
s3d.chamfer(base, CORNER_BEVEL)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=(-LEG_LENGTH / 2 + MOUNT_HOLE_OFFSET, LEG_WIDTH / 2 - MOUNT_HOLE_OFFSET))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=(-LEG_LENGTH / 2 + MOUNT_HOLE_OFFSET + MOUNT_HOLE_SPACING / 2, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=(0, -LEG_LENGTH / 2 + MOUNT_HOLE_OFFSET + MOUNT_HOLE_SPACING / 2))
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), LEG_THICKNESS), x=LEG_LENGTH / 4, y=LEG_WIDTH / 2 + SLOT_WIDTH / 2)
s3d.cut(base, slot)
path = s3d.helix(2 * GROOVE_RADIUS, GROOVE_PITCH, LEG_THICKNESS)
cutter = s3d.sweep("helical groove cutter", s3d.circle(2 * GROOVE_PROFILE_RADIUS), path)
s3d.cut(base, cutter)
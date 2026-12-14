import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_FILLET = 5.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 30.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 50.0
SLOT_SPACING = 20.0
SLOT_COUNT = 3
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0
RUNNER_CHANNEL_WIDTH = 10.0
RUNNER_CHANNEL_LENGTH = 60.0
RUNNER_CHANNEL_DEPTH = 5.0
RUNNER_DRAFT_ANGLE = 5.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")
rib = s3d.at(s3d.box("CentralRib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
slot_cutters = [s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS + RIB_HEIGHT + EDGE_CHAMFER), x=x, z=-EDGE_CHAMFER / 2) for x in (-SLOT_SPACING, 0, SLOT_SPACING)]
s3d.cut(plate, *slot_cutters)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET))
channel_bottom_width = RUNNER_CHANNEL_WIDTH - 2 * RUNNER_CHANNEL_DEPTH * 0.0875
channel_bottom_length = RUNNER_CHANNEL_LENGTH - 2 * RUNNER_CHANNEL_DEPTH * 0.0875
channel = s3d.extrude("RunnerChannelCutter", s3d.rect(channel_bottom_width, channel_bottom_length), RUNNER_CHANNEL_DEPTH, taper=-RUNNER_DRAFT_ANGLE)
channel = s3d.at(channel, z=PLATE_THICKNESS + EDGE_CHAMFER - RUNNER_CHANNEL_DEPTH)
s3d.cut(plate, channel)

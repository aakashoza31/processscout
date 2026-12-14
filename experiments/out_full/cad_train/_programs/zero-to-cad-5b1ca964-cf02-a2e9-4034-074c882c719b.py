import sand3d as s3d

LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
SLOT_COUNT = 3
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 20.0
MOUNT_HOLE_OFFSET = 5.0
FILLET_RADIUS = 1.0

half_width = CHANNEL_WIDTH / 2
half_height = CHANNEL_HEIGHT / 2
inner_half_width = half_width - WALL_THICKNESS
inner_bottom = -half_height + WALL_THICKNESS
rib_center_y = -(half_height - RIB_HEIGHT / 2)
rib_bottom = rib_center_y - RIB_HEIGHT / 2
rib_top = rib_center_y + RIB_HEIGHT / 2
rib_half_width = RIB_WIDTH / 2

outline = [(-half_width, -half_height), (half_width, -half_height), (half_width, half_height), (inner_half_width, half_height), (inner_half_width, inner_bottom), (rib_half_width, inner_bottom), (rib_half_width, rib_top), (-rib_half_width, rib_top), (-rib_half_width, inner_bottom), (-inner_half_width, inner_bottom), (-inner_half_width, half_height), (-half_width, half_height)]
channel = s3d.extrude("Channel", s3d.poly(outline, chamfer=CHAMFER_DISTANCE), LENGTH)

slots = s3d.box("slot cutter", WALL_THICKNESS + 2 * CHAMFER_DISTANCE, SLOT_WIDTH, SLOT_HEIGHT)
slots = s3d.at(slots, x=CHANNEL_WIDTH / 2 - WALL_THICKNESS / 2, y=0, z=LENGTH / 4)
slots = s3d.at(slots, on=s3d.grid(1, SLOT_COUNT, py=LENGTH / (SLOT_COUNT + 1)))
s3d.cut(channel, slots)

holes = s3d.cylinder("mount hole cutter", MOUNT_HOLE_DIAMETER, WALL_THICKNESS + 2 * CHAMFER_DISTANCE)
holes = s3d.at(holes, x=MOUNT_HOLE_OFFSET, y=CHANNEL_HEIGHT / 2 - WALL_THICKNESS / 2, z=LENGTH / 2, rx=90)
holes = s3d.at(holes, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.cut(channel, holes)
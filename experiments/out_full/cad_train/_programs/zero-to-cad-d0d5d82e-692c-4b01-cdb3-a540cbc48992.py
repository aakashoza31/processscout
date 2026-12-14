import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 15.0
VENT_CHANNEL_WIDTH = 20.0
VENT_CHANNEL_HEIGHT = 12.0
VENT_CHANNEL_LENGTH = PLATE_LENGTH - 20.0
VENT_FILLET_RADIUS = 2.0
GROOVE_WIDTH = 6.0
GROOVE_LENGTH = PLATE_LENGTH - 30.0
GROOVE_DEPTH = 2.0
GROOVE_FILLET_RADIUS = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
BOTTOM_CHAMFER = 1.0

vent_bottom_z = PLATE_THICKNESS - VENT_CHANNEL_HEIGHT
vent_half_width = VENT_CHANNEL_WIDTH / 2
vent_floor_half_width = vent_half_width - VENT_FILLET_RADIUS
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
vent_profile = s3d.poly([
    (-vent_half_width, PLATE_THICKNESS + 2),
    (vent_half_width, PLATE_THICKNESS + 2),
    (vent_half_width, vent_bottom_z + VENT_FILLET_RADIUS),
    s3d.arc(center=(vent_floor_half_width, vent_bottom_z + VENT_FILLET_RADIUS), r=VENT_FILLET_RADIUS, start=0, end=-90),
    (-vent_floor_half_width, vent_bottom_z),
    s3d.arc(center=(-vent_floor_half_width, vent_bottom_z + VENT_FILLET_RADIUS), r=VENT_FILLET_RADIUS, start=-90, end=-180),
])
vent_tool = s3d.at(s3d.extrude("vent cutter", vent_profile, PLATE_WIDTH + 4, both=True), rx=90)
s3d.cut(plate, vent_tool)
px = PLATE_LENGTH/2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER/2
py = PLATE_WIDTH/2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER/2
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2*px, 2*py))
s3d.chamfer(plate, BOTTOM_CHAMFER, edges="bottom", angle=45)

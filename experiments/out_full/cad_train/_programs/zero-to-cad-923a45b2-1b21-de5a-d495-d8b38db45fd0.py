import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
RIB_THICKNESS = 5.0
RIB_EXTENSION = 30.0
RIB_HEIGHT = 5.0
CHANNEL_DIAMETER = 15.0
CHANNEL_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
OUTER_CHAMFER = 2.0
CUTTER_EXTRA_DEPTH = PLATE_THICKNESS + RIB_HEIGHT
MOUNT_HOLE_RADIUS = MOUNT_HOLE_DIAMETER / 2
CHANNEL_RADIUS = CHANNEL_DIAMETER / 2
RIB_CORNER_CHAMFER = OUTER_CHAMFER

core = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
rib_center_y = PLATE_LENGTH / 2 - RIB_EXTENSION / 2
rib_center_x = PLATE_WIDTH / 2 - RIB_EXTENSION / 2
vertical_rib = s3d.extrude("VerticalRib", s3d.rect(RIB_THICKNESS, RIB_EXTENSION, chamfer=RIB_CORNER_CHAMFER), RIB_HEIGHT)
horizontal_rib = s3d.extrude("HorizontalRib", s3d.rect(RIB_EXTENSION, RIB_THICKNESS, chamfer=RIB_CORNER_CHAMFER), RIB_HEIGHT)
vertical_rib = s3d.at(vertical_rib, x=0, y=rib_center_y, z=PLATE_THICKNESS)
vertical_rib_other = s3d.at(s3d.copy(vertical_rib), x=0, y=-rib_center_y)
horizontal_rib = s3d.at(horizontal_rib, x=rib_center_x, y=0, z=PLATE_THICKNESS)
horizontal_rib_other = s3d.at(s3d.copy(horizontal_rib), x=-rib_center_x, y=0)
s3d.join(core, vertical_rib, vertical_rib_other, horizontal_rib, horizontal_rib_other)
s3d.hole(core, CHANNEL_DIAMETER, depth=CUTTER_EXTRA_DEPTH)
px = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER / 2
py = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIAMETER / 2
s3d.hole(core, MOUNT_HOLE_DIAMETER, on=[(px, py), (-px, py), (-px, -py), (px, -py)], depth=CUTTER_EXTRA_DEPTH)
s3d.chamfer(core, CHANNEL_CHAMFER, edges="top")
import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
SPACER_THICKNESS = 12.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_OFFSET_RADIUS = 20.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 50.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_ANGLE_STEP = 30

body = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_THICKNESS)
s3d.hole(body, INNER_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
slots = s3d.extrude("Slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SPACER_THICKNESS, both=True)
slots = s3d.at(slots, x=SLOT_OFFSET_RADIUS)
s3d.cut(body, slots, s3d.transform(s3d.copy(slots), mirror="x"))
rib_center_radius = OUTER_DIAMETER / 2 - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=(SPACER_THICKNESS-RIB_HEIGHT)/2)
ribs = s3d.at(rib, on=s3d.ring(360 // RIB_ANGLE_STEP, rib_center_radius))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
import sand3d as s3d

VALVE_BODY_DIA = 50
VALVE_BODY_LEN = 30
FLANGE_WIDTH = 80
FLANGE_THICKNESS = 5
MOUNT_HOLE_DIA = 6
MOUNT_HOLE_OFFSET = 20
CENTRAL_HOLE_DIA = 20
FILLET_RADIUS = 3
CHAMFER_SIZE = 1
VENT_SLOT_WIDTH = 5
VENT_SLOT_LEN = VALVE_BODY_LEN * 0.5
VENT_SLOT_DEPTH = 10
RIB_THICKNESS = 2
RIB_HEIGHT = VALVE_BODY_LEN * 0.8

flange = s3d.extrude("Valve flange", s3d.rect(FLANGE_WIDTH, FLANGE_WIDTH), FLANGE_THICKNESS)
s3d.fillet(flange, FILLET_RADIUS)
s3d.hole(flange, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
body = s3d.at(s3d.cylinder("Valve body", VALVE_BODY_DIA, VALVE_BODY_LEN), z=FLANGE_THICKNESS)
s3d.join(flange, body)
s3d.hole(flange, CENTRAL_HOLE_DIA)
slot = s3d.at(s3d.box("Vent slot cutter", VENT_SLOT_DEPTH + 2, VENT_SLOT_LEN, VENT_SLOT_WIDTH), x=VALVE_BODY_DIA / 2 - VENT_SLOT_DEPTH / 2 + 1, y=VALVE_BODY_LEN / 2, z=FLANGE_THICKNESS + VALVE_BODY_LEN / 2 - VENT_SLOT_WIDTH / 2)
s3d.cut(flange, slot)
rib_span = VALVE_BODY_DIA - 2 * FILLET_RADIUS
rib_x = s3d.at(s3d.box("Horizontal rib", rib_span, RIB_THICKNESS, RIB_HEIGHT), z=FLANGE_THICKNESS + 1)
rib_y = s3d.at(s3d.box("Vertical rib", RIB_THICKNESS, rib_span, RIB_HEIGHT), z=FLANGE_THICKNESS + 1)
s3d.join(flange, rib_x, rib_y)
s3d.chamfer(flange, CHAMFER_SIZE, edges="top")
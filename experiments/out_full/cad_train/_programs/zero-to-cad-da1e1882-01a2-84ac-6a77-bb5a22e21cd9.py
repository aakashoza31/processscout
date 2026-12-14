import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
FLANGE_BOTTOM_RADIUS = KNOB_RADIUS
FLANGE_TOP_RADIUS = 40.0
FLANGE_HEIGHT = 5.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
PIN_HOLE_DIAMETER = 6.0
PIN_HOLE_DEPTH = 8.0
OUTER_FILLET_RADIUS = 4.0
TOP_CHAMFER = 0.5

body = s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
flange = s3d.at(s3d.cone("flange", FLANGE_BOTTOM_RADIUS * 2, FLANGE_HEIGHT, d2=FLANGE_TOP_RADIUS * 2), z=KNOB_HEIGHT)
s3d.join(body, flange)
slot_depth = KNOB_HEIGHT - 4.0
slot_center_y = KNOB_HEIGHT / 2 - 2
slot_bottom_z = KNOB_HEIGHT + FLANGE_HEIGHT - slot_depth
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=OUTER_FILLET_RADIUS), slot_depth + TOP_CHAMFER + 1.0), y=slot_center_y, z=slot_bottom_z - TOP_CHAMFER - 1.0)
s3d.cut(body, slot)
pin_center_x = KNOB_RADIUS - WALL_THICKNESS - PIN_HOLE_DIAMETER / 2
pin_bottom_z = KNOB_HEIGHT + FLANGE_HEIGHT - PIN_HOLE_DEPTH
pin = s3d.at(s3d.cylinder("pin cutter", PIN_HOLE_DIAMETER, PIN_HOLE_DEPTH + TOP_CHAMFER + 1.0), x=pin_center_x, z=pin_bottom_z)
s3d.cut(body, pin)
s3d.chamfer(body, TOP_CHAMFER, edges="top")
import sand3d as s3d

KNOB_RADIUS = 30
KNOB_HEIGHT = 20
FLANGE_OUTER_RADIUS = 45
FLANGE_THICKNESS = 8
RECESS_DEPTH = 3
RECESS_WIDTH = 10
SHAFT_DIAMETER = 8
SLOT_WIDTH = 6
SLOT_LENGTH = 15
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
FILLET_RADIUS = 2
CHAMFER_DEPTH = 0.5
CUTTER_EXTRA_DEPTH = 2

flange = s3d.tube("flange", FLANGE_OUTER_RADIUS * 2, (KNOB_RADIUS - 5) * 2, FLANGE_THICKNESS)
knob = s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
s3d.fillet(knob, FILLET_RADIUS, edges="top")
s3d.join(flange, knob)
s3d.pocket(flange, s3d.rect(RECESS_WIDTH, RECESS_DEPTH), depth=RECESS_DEPTH, on=flange.face("bottom"))
s3d.cut(flange, s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, KNOB_HEIGHT + FLANGE_THICKNESS + CUTTER_EXTRA_DEPTH), z=KNOB_HEIGHT / 2))
s3d.hole(flange, SHAFT_DIAMETER)
s3d.hole(flange, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
s3d.chamfer(flange, CHAMFER_DEPTH, edges="bottom", angle=45)
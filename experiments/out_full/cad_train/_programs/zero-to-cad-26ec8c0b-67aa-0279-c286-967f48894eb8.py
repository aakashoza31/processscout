import sand3d as s3d

OUTER_DIAMETER = 80
CAP_THICKNESS = 12
VENTURI_OUTER_DIA = 30
VENTURI_THROAT_DIA = 10
VENTURI_LENGTH = 8
RECESS_RADIUS = 50
RECESS_DEPTH = 4
SCREW_HOLE_DIA = 4
COUNTERBORE_DIA = 6
COUNTERBORE_DEPTH = 2
SCREW_CIRCLE_RADIUS = 30
SCREW_COUNT = 4
FILLET_RADIUS = 0.8
SLOT_WIDTH = 8
SLOT_LENGTH = 30
SLOT_DEPTH = 1.5

base = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
# Axial venturi taper spans the upper eight millimetres.
venturi = s3d.at(s3d.cone("venturi", VENTURI_THROAT_DIA, VENTURI_LENGTH, d2=VENTURI_OUTER_DIA), z=CAP_THICKNESS - VENTURI_LENGTH)
s3d.cut(base, venturi)
# The broad shallow recess is limited by the cap perimeter.
s3d.pocket(base, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=base.face("top"))
s3d.hole(base, SCREW_HOLE_DIA, depth=CAP_THICKNESS, on=s3d.ring(SCREW_COUNT, SCREW_CIRCLE_RADIUS))
# Counterbore recesses start on the upper face of the recessed floor.
cb = s3d.extrude("counterbores", s3d.circle(COUNTERBORE_DIA), COUNTERBORE_DEPTH)
cb = s3d.at(cb, z=CAP_THICKNESS-RECESS_DEPTH-COUNTERBORE_DEPTH)
s3d.cut(base, s3d.at(cb, on=s3d.ring(SCREW_COUNT, SCREW_CIRCLE_RADIUS)))
# Four capsule-shaped radial slots cut down from the recessed floor.
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + CAP_THICKNESS)
slot = s3d.at(slot, x=OUTER_DIAMETER/2-SLOT_LENGTH/2, z=CAP_THICKNESS-RECESS_DEPTH-SLOT_DEPTH)
s3d.cut(base, s3d.at(slot, on=s3d.ring(4, 0, start=0)))
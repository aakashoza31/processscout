import sand3d as s3d

OUTER_DIAMETER = 50.0
CAP_HEIGHT = 20.0
SHELL_THICKNESS = 1.2
RIM_HEIGHT = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 15.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING_ANGLE = 30.0
LUG_WIDTH = 10.0
LUG_HEIGHT = 8.0
LUG_DEPTH = 5.0

TOTAL_HEIGHT = CAP_HEIGHT + RIM_HEIGHT
OUTER_RADIUS = OUTER_DIAMETER / 2
CAVITY_RADIUS = OUTER_RADIUS - SHELL_THICKNESS
CAVITY_HEIGHT = TOTAL_HEIGHT - 2 * SHELL_THICKNESS

body = s3d.cylinder("Cap", OUTER_DIAMETER, TOTAL_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
cavity = s3d.at(s3d.cylinder("Inner cavity", 2 * CAVITY_RADIUS, CAVITY_HEIGHT), z=SHELL_THICKNESS)
s3d.cut(body, cavity)

lug = s3d.at(s3d.box("Side lug", LUG_WIDTH, LUG_HEIGHT, LUG_DEPTH), z=CAP_HEIGHT / 2)
s3d.join(body, lug)

rib_center_radius = OUTER_RADIUS - SHELL_THICKNESS - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, SHELL_THICKNESS), on=s3d.ring(12, rib_center_radius), z=CAP_HEIGHT / 2)
s3d.join(body, ribs)

slot_center = OUTER_RADIUS - SHELL_THICKNESS / 2
vents = s3d.at(s3d.box("Vent cutter", SLOT_LENGTH, SLOT_WIDTH, CAP_HEIGHT + 2), on=s3d.ring(3, slot_center), z=CAP_HEIGHT / 2)
s3d.cut(body, vents)

s3d.hole(body, MOUNTING_HOLE_DIA, on=s3d.ring(4, MOUNTING_HOLE_OFFSET))
import sand3d as s3d
OUTER_DIAMETER = 80.0
CAP_THICKNESS = 8.0
RECESS_RADIUS = 25.0
RECESS_DEPTH = 4.0
GAUGE_HOLE_DIAMETER = 10.0
EDGE_FILLET = 2.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 15.0
RIB_WIDTH = 4.0
RIB_COUNT = 4
SLOT_WIDTH = 3.0
SLOT_LENGTH = 10.0
SLOT_SPACING_ANGLE = 30.0
CUTTER_EXTRA = 2.0

base = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
lip = s3d.at(s3d.extrude("rounded square lip", s3d.rect(OUTER_DIAMETER - 2 * EDGE_FILLET, OUTER_DIAMETER - 2 * EDGE_FILLET, r=EDGE_FILLET), EDGE_FILLET), z=CAP_THICKNESS - EDGE_FILLET)
s3d.join(base, lip)
s3d.pocket(base, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=base.face("top"))
s3d.hole(base, GAUGE_HOLE_DIAMETER)
tabs = s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_WIDTH), on=s3d.ring(4, OUTER_DIAMETER / 2 - TAB_HEIGHT / 2))
s3d.join(base, tabs)
rib_length = OUTER_DIAMETER / 2 - RECESS_RADIUS
ribs = s3d.at(s3d.box("radial rib", RIB_WIDTH, rib_length, CAP_THICKNESS), y=RECESS_RADIUS + rib_length / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(base, ribs)
slots = s3d.at(s3d.box("rim slot cutter", SLOT_WIDTH, SLOT_LENGTH, CAP_THICKNESS / 2 + CUTTER_EXTRA), z=CAP_THICKNESS - CAP_THICKNESS / 4 + CUTTER_EXTRA / 2, on=s3d.ring(int(360 / SLOT_SPACING_ANGLE), OUTER_DIAMETER / 2 - SLOT_LENGTH / 2))
s3d.cut(base, slots)
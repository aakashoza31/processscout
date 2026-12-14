import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 15.0
FLANGE_THICKNESS = 8.0
HUB_RADIUS = 10.0
HUB_LENGTH = 20.0
CHAMFER_DISTANCE = 1.0
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_PITCH = 30.0
BOLT_HOLE_COUNT = 6
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = HUB_LENGTH / 2.0
SHAFT_BORE_DIA = 6.0
EDGE_FILLET_RADIUS = 1.0
flange = s3d.cylinder("flange", OUTER_RADIUS * 2, HUB_LENGTH)
s3d.hole(flange, HUB_RADIUS * 2)
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=30)
s3d.hole(flange, BOLT_HOLE_DIA, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_HOLE_PITCH))
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, FLANGE_THICKNESS, SLOT_WIDTH), x=OUTER_RADIUS - SLOT_OFFSET, y=FLANGE_THICKNESS / 2, z=HUB_LENGTH / 2 - SLOT_WIDTH / 2)
s3d.cut(flange, slot)
disc = s3d.cylinder("internal rib disc", INNER_RADIUS * 2, RIB_HEIGHT)
bar = s3d.at(s3d.box("radial rib", RIB_THICKNESS, INNER_RADIUS * 2, RIB_HEIGHT), z=RIB_HEIGHT)
s3d.join(flange, disc, bar)
s3d.hole(flange, SHAFT_BORE_DIA)
s3d.fillet(flange, EDGE_FILLET_RADIUS, edges="bottom")
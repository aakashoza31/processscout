import sand3d as s3d

OUTER_WIDTH = 40.0
OUTER_LENGTH = 30.0
SPACER_THICKNESS = 6.0
CENTRAL_HOLE_DIAMETER = 8.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_RADIUS = 12.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_MARGIN = 5.0

spacer = s3d.extrude("Spacer", s3d.rect(OUTER_WIDTH, OUTER_LENGTH, r=FILLET_RADIUS), SPACER_THICKNESS)
s3d.chamfer(spacer, CHAMFER_DISTANCE, edges="bottom")
s3d.hole(spacer, CENTRAL_HOLE_DIAMETER)
slot_tool = s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, SPACER_THICKNESS + 2 * RIB_HEIGHT)
s3d.cut(spacer, s3d.at(slot_tool, x=SLOT_RADIUS, z=-RIB_HEIGHT), s3d.at(s3d.copy(slot_tool), x=-SLOT_RADIUS / 2, y=10.39, z=-RIB_HEIGHT), s3d.at(s3d.copy(slot_tool), x=-SLOT_RADIUS / 2, y=-10.39, z=-RIB_HEIGHT))
long_rib = s3d.at(s3d.box("Longitudinal rib", RIB_THICKNESS, OUTER_LENGTH - 2 * RIB_MARGIN, RIB_HEIGHT), z=SPACER_THICKNESS)
cross_rib = s3d.at(s3d.box("Cross rib", OUTER_WIDTH - 2 * RIB_MARGIN, RIB_THICKNESS, RIB_HEIGHT), z=SPACER_THICKNESS)
s3d.join(spacer, long_rib, cross_rib)
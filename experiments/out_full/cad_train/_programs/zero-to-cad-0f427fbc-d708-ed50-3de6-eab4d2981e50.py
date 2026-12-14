import sand3d as s3d

OUTER_DIAMETER = 80.0
CENTRAL_HOLE_DIAMETER = 12.0
PLATE_THICKNESS = 8.0
EDGE_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
GROOVE_MARGIN = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 4
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 30.0
RIB_SPACING_ANGLE = 30.0

outer_radius = OUTER_DIAMETER / 2
slot_radius = outer_radius - SLOT_WIDTH / 2
rib_center_radius = (CENTRAL_HOLE_DIAMETER / 2 + outer_radius) / 2
rib_overlap = EDGE_FILLET_RADIUS / 10
origin_shift = RIB_HEIGHT / 2 + rib_overlap
plate_lift = origin_shift + EDGE_FILLET_RADIUS * 0.35

plate = s3d.at(s3d.cylinder("parametric plate", OUTER_DIAMETER, PLATE_THICKNESS), z=plate_lift)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top bottom")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
groove_outer_radius = outer_radius - GROOVE_MARGIN
groove_inner_radius = groove_outer_radius - GROOVE_WIDTH
groove = s3d.at(s3d.tube("groove cutter", 2 * groove_outer_radius, 2 * groove_inner_radius, GROOVE_DEPTH), z=plate_lift + PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, groove)
slot_tool = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS * 2)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_radius), z=plate_lift + PLATE_THICKNESS / 2)
s3d.cut(plate, slots)
rib = s3d.box("underside rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT + rib_overlap)
ribs = s3d.at(rib, on=s3d.ring(12, rib_center_radius), z=0)
s3d.join(plate, ribs)

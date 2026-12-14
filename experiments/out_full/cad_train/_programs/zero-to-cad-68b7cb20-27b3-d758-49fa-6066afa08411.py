import sand3d as s3d

OUTER_FLAT_TO_FLAT = 80.0
PLATE_THICKNESS = 8.0
INNER_DOME_RADIUS = 20.0
DOME_DEPTH = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 5.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0

outer_radius = OUTER_FLAT_TO_FLAT / (3 ** 0.5)
slot_center_distance = outer_radius - SLOT_OFFSET - SLOT_WIDTH / 2
inner_slot_radius = slot_center_distance - SLOT_LENGTH / 2
rib_limit_radius = inner_slot_radius - RIB_SPACING
plate = s3d.extrude("plate", s3d.polygon(6, outer_radius), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
sphere = s3d.at(s3d.sphere("dome cutter", 2 * INNER_DOME_RADIUS), z=PLATE_THICKNESS - DOME_DEPTH - INNER_DOME_RADIUS)
s3d.cut(plate, sphere)

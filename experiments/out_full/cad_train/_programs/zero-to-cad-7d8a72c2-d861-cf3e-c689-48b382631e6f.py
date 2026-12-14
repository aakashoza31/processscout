import sand3d as s3d

CAP_LENGTH = 80.0
CAP_WIDTH = 60.0
CAP_THICKNESS = 12.0
WALL_THICKNESS = 2.0
SEAL_RADIUS = 15.0
SEAL_DEPTH = 4.0
INNER_HOLE_DIA = 10.0
FILLET_RADIUS = 0.5
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 8.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 4
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0

cavity_length = CAP_LENGTH - 2 * WALL_THICKNESS
cavity_width = CAP_WIDTH - 2 * WALL_THICKNESS
cavity_height = CAP_THICKNESS - WALL_THICKNESS
slot_spacing = (CAP_WIDTH - 2 * WALL_THICKNESS - SLOT_COUNT * SLOT_WIDTH) / (SLOT_COUNT + 1)
slot_cutter_depth = WALL_THICKNESS + 0.1
boolean_overlap = 0.1
slot_span = (SLOT_COUNT - 1) * slot_spacing

cap = s3d.box("cap", CAP_LENGTH, CAP_WIDTH, CAP_THICKNESS)
cavity = s3d.at(s3d.box("cavity", cavity_length, cavity_width, cavity_height + boolean_overlap), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
seal = s3d.at(s3d.cylinder("seal_recess", 2 * SEAL_RADIUS, SEAL_DEPTH + boolean_overlap), z=-boolean_overlap)
s3d.cut(cap, seal)
rib = s3d.at(s3d.box("top_rib", RIB_WIDTH, cavity_width, RIB_HEIGHT), z=CAP_THICKNESS - RIB_HEIGHT)
s3d.join(cap, rib)
s3d.fillet(cap, FILLET_RADIUS, edges="all")
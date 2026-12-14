import sand3d as s3d
BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 10.0
WALL_THICKNESS = 3.0
HINGE_PIN_DIAMETER = 12.0
CLEARANCE = 2.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
CSK_HOLE_DIAMETER = 10.0
CSK_COUNTERSINK_DIAMETER = 16.0
CSK_HEAD_DEPTH = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 30.0
RIB_THICK = 3.0
POCKET_DEPTH = 4.0
POCKET_MARGIN = 5.0
plate = s3d.box("Plate", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
plate = s3d.fillet(plate, FILLET_RADIUS, edges="side")
cavity = s3d.at(s3d.box("Cavity", BASE_WIDTH - 2 * WALL_THICKNESS, BASE_HEIGHT - 2 * WALL_THICKNESS, BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
plate = s3d.cut(plate, cavity)
s3d.hole(plate, CSK_HOLE_DIAMETER, on=(0, BASE_HEIGHT / 2 - WALL_THICKNESS - CSK_HOLE_DIAMETER / 2 - 5.0), csk=(CSK_COUNTERSINK_DIAMETER, 90))
s3d.hole(plate, HINGE_PIN_DIAMETER + CLEARANCE)
slot_depth = BASE_THICKNESS - WALL_THICKNESS
slot = s3d.at(s3d.box("Front slot", SLOT_LENGTH, slot_depth, SLOT_WIDTH), y=BASE_HEIGHT / 2 - slot_depth / 2, z=BASE_THICKNESS / 2 - SLOT_WIDTH / 2)
plate = s3d.cut(plate, slot)
pocket = s3d.box("Underside pocket", BASE_WIDTH - 2 * POCKET_MARGIN, BASE_HEIGHT - 2 * POCKET_MARGIN, POCKET_DEPTH)
plate = s3d.cut(plate, pocket)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICK), z=-RIB_THICK)
plate = s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
HOLE_CLEARANCE_DIA = 5.5
HOLE_OFFSET = 12.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.5
FLANGE_OUTER = 30.0
FLANGE_HEIGHT = 6.0
FLANGE_HOLE_RADIUS = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
base = s3d.at(base, z=RIB_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.hole(base, HOLE_CLEARANCE_DIA, on=s3d.grid(2, 2, BASE_LENGTH - 2 * HOLE_OFFSET, BASE_WIDTH - 2 * HOLE_OFFSET))
flange = s3d.box("Flange", FLANGE_OUTER, FLANGE_OUTER, FLANGE_HEIGHT)
flange = s3d.chamfer(flange, CHAMFER_SIZE, edges="top")
flange = s3d.at(flange, z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, flange)
s3d.hole(base, 2 * FLANGE_HOLE_RADIUS)
slot = s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, FLANGE_HEIGHT + CHAMFER_SIZE)
slot = s3d.at(slot, z=BASE_THICKNESS + FLANGE_HEIGHT + RIB_HEIGHT - (FLANGE_HEIGHT + CHAMFER_SIZE) / 2)
s3d.cut(base, slot)
rib_x = s3d.box("Long underside rib", BASE_LENGTH - 20, RIB_THICKNESS, RIB_HEIGHT)
rib_y = s3d.box("Cross underside rib", RIB_THICKNESS, BASE_WIDTH - 20, RIB_HEIGHT)
s3d.join(base, rib_x, rib_y)
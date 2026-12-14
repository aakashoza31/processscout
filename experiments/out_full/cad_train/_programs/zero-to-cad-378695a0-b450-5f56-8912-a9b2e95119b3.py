import sand3d as s3d

BASE_LENGTH = 100.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_SPACING = 12.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 60.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
M3_DIAMETER = 3.0

def make_rib(y):
    rib = s3d.at(s3d.box("Rib", BASE_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=y, z=BASE_THICKNESS)
    return s3d.fillet(rib, FILLET_RADIUS, edges="all")

result = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(result, M3_DIAMETER, on=s3d.grid(2, 2, BASE_LENGTH - 20.0, BASE_WIDTH - 20.0))
s3d.fillet(result, FILLET_RADIUS, edges="side")
ribs = [make_rib(-24.0), make_rib(-12.0), make_rib(0.0), make_rib(12.0), make_rib(24.0)]
s3d.join(result, ribs)
slots = s3d.at(s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 26.0), on=s3d.grid(1, 5, 0, RIB_SPACING).move(y=-24.0), z=-24.0)
s3d.cut(result, slots)
s3d.chamfer(result, CHAMFER_DISTANCE, angle=45)
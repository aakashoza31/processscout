import sand3d as s3d

BASE_LENGTH = 100.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
CORNER_FILLET = 2.0
RIB_WIDTH = 8.0
RIB_BODY_LENGTH = 80.0
RIB_HEIGHT = 12.0
RIB_SPACING = 20.0
RIB_COUNT = 3
HOLE_OFFSET = 20.0
HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.5
WIRING_SLOT_WIDTH = 12.0
WIRING_SLOT_LENGTH = 40.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_LENGTH, r=CORNER_FILLET), BASE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET)])

def rib(x):
    part = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_BODY_LENGTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
    notch = s3d.box("Rib notch tool", RIB_WIDTH / 2, 3.0, RIB_HEIGHT / 2 + BASE_THICKNESS + RIB_HEIGHT)
    notch = s3d.at(notch, x=0, y=RIB_BODY_LENGTH / 2 - 3.0, z=BASE_THICKNESS - RIB_HEIGHT / 2)
    s3d.cut(part, notch)
    return s3d.at(part, x=x, z=BASE_THICKNESS)

ribs = [rib(-RIB_SPACING), rib(0), rib(RIB_SPACING)]
s3d.join(base, ribs)
slot = s3d.box("Wiring slot tool", WIRING_SLOT_WIDTH, WIRING_SLOT_LENGTH, BASE_THICKNESS + RIB_HEIGHT + BASE_THICKNESS + RIB_HEIGHT)
slot = s3d.at(slot, z=-BASE_THICKNESS + RIB_HEIGHT / 2)
s3d.cut(base, slot)
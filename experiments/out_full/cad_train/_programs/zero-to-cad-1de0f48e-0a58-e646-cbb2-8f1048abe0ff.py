import sand3d as s3d

TOTAL_HEIGHT = 40.0
STEP_HEIGHT = 8.0
INITIAL_WIDTH = 80.0
INITIAL_DEPTH = 60.0
FINAL_WIDTH = 50.0
FINAL_DEPTH = 40.0
WALL_THICKNESS = 5.0
LIP_FILLET_RADIUS = 2.0
THROUGH_HOLE_DIAMETER = 6.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING = 30.0

base = s3d.at(s3d.rect(INITIAL_WIDTH, INITIAL_DEPTH), z=0)
mid1 = s3d.at(s3d.rect(74, 56), z=8)
mid2 = s3d.at(s3d.rect(68, 52), z=16)
mid3 = s3d.at(s3d.rect(62, 48), z=24)
mid4 = s3d.at(s3d.rect(56, 44), z=32)
top = s3d.at(s3d.rect(FINAL_WIDTH, FINAL_DEPTH), z=40)
body = s3d.loft("CableClamp", base, mid1, mid2, mid3, mid4, top)
ib = s3d.at(s3d.rect(66.5, 47.5), z=5)
it = s3d.at(s3d.rect(43.5, 32.5), z=35)
cavity = s3d.loft("InteriorCavity", ib, it)
s3d.cut(body, cavity)
s3d.hole(body, THROUGH_HOLE_DIAMETER, on=(0, 0), depth=TOTAL_HEIGHT)
slot = s3d.box("SlotCutter", SLOT_WIDTH, WALL_THICKNESS * 4, SLOT_LENGTH)
s3d.at(slot, y=INITIAL_DEPTH / 2, z=TOTAL_HEIGHT / 2 - SLOT_LENGTH / 2)
s3d.cut(body, slot)
rib = s3d.box("BottomRib", RIB_SPACING * 2, RIB_THICKNESS, RIB_HEIGHT)
s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(body, rib)
s3d.transform(body, z=RIB_HEIGHT)
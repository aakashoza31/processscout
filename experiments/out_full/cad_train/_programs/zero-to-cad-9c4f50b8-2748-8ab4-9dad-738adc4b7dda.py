import sand3d as s3d

OUTER_DIAMETER = 80
LENGTH = 30
WALL_THICKNESS = 5
BORE_DIAMETER = 20
KEYSEAT_WIDTH = 10
KEYSEAT_DEPTH = 5
CHAMFER_DISTANCE = 2
MOUNTING_HOLE_DIA = 5
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_RADIUS_OFFSET = 37.5
RIB_WIDTH = 8
RIB_HEIGHT = 12
RIB_THICKNESS = 3
SLOT_WIDTH = 6
SLOT_HEIGHT = 15

base = s3d.cylinder("base", OUTER_DIAMETER, LENGTH)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.hole(base, BORE_DIAMETER)
s3d.hole(base, BORE_DIAMETER, csk=(BORE_DIAMETER + 2 * CHAMFER_DISTANCE, 90), on=base.face("top"))
# The lower mouth receives the same countersink, approached from below.
s3d.hole(base, BORE_DIAMETER, csk=(BORE_DIAMETER + 2 * CHAMFER_DISTANCE, 90), on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_RADIUS_OFFSET))
keyseat = s3d.box("keyseat", KEYSEAT_DEPTH + CHAMFER_DISTANCE, KEYSEAT_DEPTH, KEYSEAT_WIDTH)
keyseat = s3d.at(keyseat, x=OUTER_DIAMETER / 2 - KEYSEAT_DEPTH / 2, y=0, z=LENGTH / 2 - KEYSEAT_WIDTH / 2)
s3d.cut(base, keyseat)
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=RIB_WIDTH / 2, y=OUTER_DIAMETER / 2 - RIB_THICKNESS / 2, z=LENGTH / 3 - RIB_HEIGHT / 2)
s3d.join(base, rib)
slot = s3d.box("slot", SLOT_WIDTH + CHAMFER_DISTANCE, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - SLOT_WIDTH / 2, y=0, z=3 * LENGTH / 4 - SLOT_HEIGHT / 2)
s3d.cut(base, slot)
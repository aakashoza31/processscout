import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
BORE_RADIUS = 8.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 30.0
SLOT_DEPTH = 15.0
RIB_WIDTH = 6.0
RIB_DEPTH = 30.0
RIB_HEIGHT = 4.0
RIB_SPACING = 10.0
RIB_COUNT = 3
FILLET_RADIUS = 0.5
base = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.hole(base, 2 * BORE_RADIUS, depth=HEIGHT / 2, on=base.face("top"))
slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH + HEIGHT, SLOT_WIDTH, SLOT_HEIGHT), x=LENGTH / 2 - SLOT_DEPTH / 2, y=0, z=HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(base, slot)
ribs = s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_DEPTH + (RIB_COUNT - 1) * RIB_SPACING), RIB_HEIGHT)
ribs = s3d.at(ribs, z=HEIGHT)
s3d.join(base, ribs)
s3d.fillet(base, FILLET_RADIUS, edges="top")
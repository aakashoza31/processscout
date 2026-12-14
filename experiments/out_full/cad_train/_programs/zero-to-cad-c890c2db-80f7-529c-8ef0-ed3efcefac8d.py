import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 50.0
PLATE_THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = 5.0
FILLET_RADIUS = 2.0
CENTRAL_BOSS_DIA = 20.0
CENTRAL_BOSS_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_HEIGHT = 2.0

plate = s3d.cylinder("parametric solid", OUTER_DIA, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + FILLET_RADIUS)
slot_tool = s3d.at(slot_tool, z=PLATE_THICKNESS - SLOT_DEPTH)
slots = s3d.at(slot_tool, on=s3d.ring(4, 0))
s3d.cut(plate, slots)
boss = s3d.at(s3d.cylinder("central boss", CENTRAL_BOSS_DIA, CENTRAL_BOSS_HEIGHT), z=PLATE_THICKNESS - FILLET_RADIUS / 10)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("underside rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT + FILLET_RADIUS / 10), on=s3d.grid(4, 4, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
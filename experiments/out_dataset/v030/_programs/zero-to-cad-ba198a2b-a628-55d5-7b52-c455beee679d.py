import sand3d as s3d

SLEEVE_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
BORE_DIAMETER_START = OUTER_DIAMETER - 2 * WALL_THICKNESS
BORE_DIAMETER_END = BORE_DIAMETER_START - 10.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_DEPTH = WALL_THICKNESS + 1.0
FRONT_CHAMFER = 1.5
REAR_FILLET_RADIUS = 2.0

sleeve = s3d.cylinder("Sleeve", OUTER_DIAMETER, SLEEVE_LENGTH)
bore = s3d.cone("Bore cutter", BORE_DIAMETER_START, SLEEVE_LENGTH + 4.0, d2=BORE_DIAMETER_END)
bore = s3d.at(bore, z=-2.0)
sleeve = s3d.cut(sleeve, bore)
slot = s3d.box("Vent slot cutter", VENT_SLOT_DEPTH, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2.0 - VENT_SLOT_DEPTH / 2.0, z=SLEEVE_LENGTH / 2.0)
sleeve = s3d.cut(sleeve, slot)
sleeve = s3d.chamfer(sleeve, FRONT_CHAMFER, edges="top")
sleeve = s3d.fillet(sleeve, REAR_FILLET_RADIUS, edges="bottom")
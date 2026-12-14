import sand3d as s3d

KNOB_DIAMETER = 40.0
SLEEVE_LENGTH = 30.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 10.0
FILLET_RADIUS = 0.5

sleeve = s3d.revolve("Sleeve", [(0, 0), (20, 0), (20, 29.5), s3d.arc(center=(19.5, 29.5), r=0.5, start=0, end=90), (18.5, 30), s3d.arc(center=(18.5, 29.5), r=0.5, start=90, end=180), (18, 2), (0, 2)])
cutter = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, WALL_THICKNESS * 1.5)
cutter = s3d.at(cutter, x=KNOB_DIAMETER / 2 - WALL_THICKNESS / 2, y=SLEEVE_LENGTH / 2)
s3d.cut(sleeve, cutter)
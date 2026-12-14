import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
MATERIAL_THICKNESS = 8.0
BRACKET_DEPTH = 20.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = BRACKET_DEPTH
SLOT_SPACING = 20.0
SLOT_OFFSET_START = 12.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 2.7
HOLE_OFFSET = 10.0

vertical_leg = s3d.box("Bracket", MATERIAL_THICKNESS, LEG_LENGTH, BRACKET_DEPTH)
horizontal_leg = s3d.box("Horizontal leg", LEG_WIDTH, MATERIAL_THICKNESS, BRACKET_DEPTH)
s3d.join(vertical_leg, horizontal_leg)
s3d.chamfer(vertical_leg, CHAMFER_SIZE)
slot = s3d.box("Slot cutter", SLOT_WIDTH, BRACKET_DEPTH, SLOT_HEIGHT)
slot = s3d.at(slot, y=-BRACKET_DEPTH/2 + MATERIAL_THICKNESS/2)
s3d.cut(vertical_leg, s3d.at(slot, on=s3d.grid(3, 1, SLOT_SPACING).move(x=SLOT_OFFSET_START + SLOT_SPACING)))
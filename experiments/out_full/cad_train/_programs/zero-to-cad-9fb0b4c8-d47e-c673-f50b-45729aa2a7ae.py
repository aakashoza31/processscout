import sand3d as s3d

SHORT_LEG_LENGTH = 50.0
LONG_LEG_LENGTH = 80.0
LEG_THICKNESS = 6.0
EXTRUDE_LENGTH = 60.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_CENTER_SPACING = 30.0
SLOT_OFFSET_FROM_CORNER = 10.0
CHAMFER_SIZE = 0.8
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_SPACING = 40.0
BOLT_HOLE_OFFSET = 20.0

profile = [(-SHORT_LEG_LENGTH / 2, -LONG_LEG_LENGTH / 2), (SHORT_LEG_LENGTH / 2, -LONG_LEG_LENGTH / 2), (SHORT_LEG_LENGTH / 2, -LONG_LEG_LENGTH / 2 + LEG_THICKNESS), (-SHORT_LEG_LENGTH / 2 + LEG_THICKNESS, -LONG_LEG_LENGTH / 2 + LEG_THICKNESS), (-SHORT_LEG_LENGTH / 2 + LEG_THICKNESS, LONG_LEG_LENGTH / 2), (-SHORT_LEG_LENGTH / 2, LONG_LEG_LENGTH / 2)]
part = s3d.extrude("L_profile", profile, EXTRUDE_LENGTH)
s3d.chamfer(part, CHAMFER_SIZE)
first_hole = -EXTRUDE_LENGTH / 2 + BOLT_HOLE_OFFSET
second_hole = first_hole + BOLT_HOLE_SPACING
bolt_frames = [s3d.Frame((0, LONG_LEG_LENGTH / 2, EXTRUDE_LENGTH / 2 + first_hole), normal=(0, 1, 0)), s3d.Frame((0, LONG_LEG_LENGTH / 2, EXTRUDE_LENGTH / 2 + second_hole), normal=(0, 1, 0))]
s3d.hole(part, BOLT_HOLE_DIAMETER, on=bolt_frames, depth=LEG_THICKNESS)
slot1 = -EXTRUDE_LENGTH / 2 + SLOT_OFFSET_FROM_CORNER + SLOT_LENGTH / 2
slot2 = slot1 + SLOT_CENTER_SPACING
slot_frames = [s3d.Frame((SHORT_LEG_LENGTH / 2, LEG_THICKNESS / 2 + slot1 - LONG_LEG_LENGTH / 2, EXTRUDE_LENGTH / 2), normal=(-1, 0, 0)), s3d.Frame((SHORT_LEG_LENGTH / 2, LEG_THICKNESS / 2 + slot2 - LONG_LEG_LENGTH / 2, EXTRUDE_LENGTH / 2), normal=(-1, 0, 0))]
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * LEG_THICKNESS)
s3d.cut(part, s3d.at(slot_tool, on=slot_frames))
s3d.delete(slot_tool)
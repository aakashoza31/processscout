import sand3d as s3d

INNER_DIA = 12.0
OUTER_DIA = 30.0
HEIGHT = 10.0
FLANGE_EXTRA = 5.0
FLANGE_HEIGHT = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 15.0
SLOT_FILLET = 0.6
SET_SCREW_DIA = 3.0
LUBRICANT_HOLE_DIA = 2.0
CHAMFER_LEN = 0.5
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0

part = s3d.tube("Body", OUTER_DIA, INNER_DIA, HEIGHT)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=INNER_DIA / 2 + RIB_HEIGHT / 2, z=HEIGHT / 2)
s3d.join(part, rib)
flange = s3d.extrude("Flange", s3d.circle(OUTER_DIA + FLANGE_EXTRA), FLANGE_HEIGHT, on=part.face("top"))
s3d.chamfer(flange, CHAMFER_LEN, edges="top")
s3d.join(part, flange)
s3d.hole(part, SET_SCREW_DIA, on=s3d.Frame((0, 0, HEIGHT / 2), normal=(0, 1, 0)), depth=OUTER_DIA + CHAMFER_LEN)
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=SLOT_FILLET)
slot_depth = (OUTER_DIA - INNER_DIA) / 2
slot_center_x = (INNER_DIA / 2 + OUTER_DIA / 2) / 2
slot_tool = s3d.extrude("Slot", slot_profile, slot_depth, both=True)
s3d.cut(part, s3d.at(s3d.copy(slot_tool), x=slot_center_x, z=HEIGHT / 2), s3d.at(slot_tool, x=-slot_center_x, z=HEIGHT / 2))
s3d.hole(part, LUBRICANT_HOLE_DIA, on=part.face("top"), depth=FLANGE_HEIGHT + CHAMFER_LEN * 2)
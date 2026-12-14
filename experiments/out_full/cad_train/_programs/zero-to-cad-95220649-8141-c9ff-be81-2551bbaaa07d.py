import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 8
HOLE_DIA = 5
HOLE_SPACING = 30
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_LENGTH = BRACKET_LENGTH - 20
CHAMFER_DIST = 1
SLOT_WIDTH = 8
SLOT_LENGTH = 20
SIDE_RELIEF_RADIUS = 2

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_LENGTH), BRACKET_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
slot_tool = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS)
s3d.cut(plate, slot_tool)
rib_profile = s3d.poly([(-RIB_WIDTH/2, -RIB_LENGTH/2), (RIB_WIDTH/2, -RIB_LENGTH/2), (RIB_WIDTH/2, RIB_LENGTH/2-CHAMFER_DIST), (RIB_WIDTH/2-CHAMFER_DIST, RIB_LENGTH/2), (-RIB_WIDTH/2+CHAMFER_DIST, RIB_LENGTH/2), (-RIB_WIDTH/2, RIB_LENGTH/2-CHAMFER_DIST)])
rib = s3d.extrude("rib", rib_profile, RIB_HEIGHT, on=plate.face("top"))
s3d.join(plate, rib)
s3d.fillet(plate, SIDE_RELIEF_RADIUS, edges="side")
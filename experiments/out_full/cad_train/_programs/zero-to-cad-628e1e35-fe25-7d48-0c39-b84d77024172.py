import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 6.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0
SIDE_RIB_WIDTH = 4.0
SIDE_RIB_HEIGHT = 5.0
TAB_LENGTH = 15.0
TAB_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
CABLE_SLOT_WIDTH = 8.0
CHAMFER_DISTANCE = 2.0

plate = s3d.box("Bracket plate", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
slot = s3d.extrude("Cable slot", s3d.rect(BRACKET_LENGTH, CABLE_SLOT_WIDTH), BRACKET_THICKNESS)
s3d.cut(plate, slot)
side_ribs = s3d.at(s3d.box("Side rib", SIDE_RIB_WIDTH, BRACKET_WIDTH, SIDE_RIB_HEIGHT), x=BRACKET_LENGTH / 2 - SIDE_RIB_WIDTH / 2, z=BRACKET_THICKNESS)
other_side_ribs = s3d.transform(s3d.copy(side_ribs), mirror="x")
s3d.join(plate, side_ribs, other_side_ribs)
central_rib = s3d.box("Central rib", RIB_WIDTH, BRACKET_LENGTH, RIB_HEIGHT)
s3d.chamfer(central_rib, CHAMFER_DISTANCE, edges="top")
s3d.at(central_rib, z=BRACKET_THICKNESS)
s3d.join(plate, central_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING / 2))
import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
OUTER_BEVEL = 1.0
OPENING_DIAMETER = 30.0
HEX_HOLE_SIDE = 5.0
HEX_HOLE_SPACING = 20.0
ETCHING_DEPTH = 0.5
ENGRAVE_FONTSIZE = 12.0
RIB_WIDTH = 10.0
RIB_LENGTH = 60.0
RIB_THICKNESS = 2.0
MARGIN = OUTER_BEVEL + 5.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=OUTER_BEVEL), PLATE_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, OPENING_DIAMETER)
s3d.hole(plate, HEX_HOLE_SIDE * 2.0, on=s3d.grid(3, 4, HEX_HOLE_SPACING * 3**0.5, HEX_HOLE_SPACING * 1.5).move(y=-30.0))
s3d.hole(plate, HEX_HOLE_SIDE * 2.0, on=s3d.grid(4, 3, HEX_HOLE_SPACING * 3**0.5, HEX_HOLE_SPACING * 1.5).move(y=-15.0, x=-17.32))
text = s3d.extrude("Engraving", s3d.text("COVER", ENGRAVE_FONTSIZE), ETCHING_DEPTH)
s3d.at(text, z=0)
s3d.cut(plate, text)
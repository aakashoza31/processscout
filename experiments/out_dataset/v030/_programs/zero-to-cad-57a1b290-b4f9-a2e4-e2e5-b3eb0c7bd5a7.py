import sand3d as s3d

HORIZONTAL_LENGTH = 80.0
VERTICAL_HEIGHT = 70.0
FLANGE_WIDTH = 20.0
BRACKET_THICKNESS = 8.0
VERTICAL_THICKNESS = 20.0
CHAMFER = 1.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 5.0
HOLE_SPACING = 18.0

plate = s3d.extrude("L bracket", s3d.poly([
    (-40, -35), (40, -35), (40, -15), (-20, -15),
    (-20, 35), (-40, 35)
], chamfer=CHAMFER), BRACKET_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=-42.5, y=-29)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH,
         on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(x=20, y=-25).offset(0))
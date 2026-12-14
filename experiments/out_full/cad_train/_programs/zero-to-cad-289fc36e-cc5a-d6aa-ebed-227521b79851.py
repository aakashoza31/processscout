import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
WEB_THICKNESS = 6.0
CHAMFER_LEN = 4.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 15.0
NUM_HOLES_PER_LEG = 3
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0

bracket = s3d.extrude("Bracket", s3d.poly([(-40, -40), (36, -40), (40, -36), (40, -24), (36, -20), (-20, -20), (-20, 36), (-24, 40), (-36, 40), (-40, 36)]), WEB_THICKNESS)
s3d.pocket(bracket, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=WEB_THICKNESS / 2, on=bracket.face("top").move(y=-30))
s3d.hole(bracket, HOLE_DIAMETER, on=[(-25, -30), (-5, -30), (15, -30), (-30, -25), (-30, -5), (-30, 15)])
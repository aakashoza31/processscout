import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 70.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 3.0

bracket = s3d.extrude("L_bracket", s3d.poly([
    (-40.0, -35.0),
    (40.0, -35.0),
    (40.0, 15.0),
    (-17.0, 15.0),
    s3d.arc(center=(-17.0, 18.0), r=FILLET_RADIUS, start=-90, end=-180),
    (-40.0, 35.0),
]), THICKNESS)
s3d.pocket(bracket, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH,
           on=bracket.face("top").move(x=-15.0, y=-25.0))
s3d.hole(bracket, HOLE_DIAMETER, on=(-30.0, 25.0))
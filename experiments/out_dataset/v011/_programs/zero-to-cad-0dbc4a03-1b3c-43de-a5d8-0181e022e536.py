import sand3d as s3d

LEG_A_LENGTH = 80.0
LEG_B_LENGTH = 60.0
LEG_WIDTH = 30.0
THICKNESS = 10.0
FILLET_RADIUS = 6.0
COUNTERBORE_DIAMETER = 10.5
COUNTERBORE_CSIZE = 16.0
COUNTERBORE_DEPTH = 11.0
DRILL_HOLE_DIAMETER = 5.0
COUNTERBORE_OFFSET_ALONG_A = 40.0
DRILL_OFFSET_ALONG_B = 20.0

bracket = s3d.extrude("L_bracket", s3d.poly([
    (-40.0, -30.0),
    (40.0, -30.0),
    (40.0, 0.0),
    (-4.0, 0.0),
    s3d.arc(center=(-4.0, 6.0), r=FILLET_RADIUS, start=180, end=90),
    (-10.0, 30.0),
    (-40.0, 30.0),
]), THICKNESS)
s3d.hole(bracket, COUNTERBORE_DIAMETER, on=(0.0, -15.0), cbore=(COUNTERBORE_CSIZE, COUNTERBORE_DEPTH))
s3d.hole(bracket, DRILL_HOLE_DIAMETER, on=(-25.0, 20.0))
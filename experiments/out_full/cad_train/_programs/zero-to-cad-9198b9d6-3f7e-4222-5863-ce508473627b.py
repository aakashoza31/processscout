import sand3d as s3d

LONG_LEG = 80.0
SHORT_LEG = 50.0
WIDTH = 20.0
THICKNESS = 8.0
FILLET_RADIUS = 6.0
HOLE_DIAMETER = 12.0
HOLE_OFFSET = 25.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0

body = s3d.extrude("LBracket", s3d.poly([
    (-40.0, -20.0),
    (40.0, -20.0),
    (40.0, 0.0),
    (4.0, 0.0),
    s3d.arc(center=(4.0, 6.0), r=FILLET_RADIUS, start=-90.0, end=0.0),
    (10.0, 20.0),
    (-40.0, 20.0),
]), THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=(35.0, -10.0))
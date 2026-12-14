import sand3d as s3d

SHAFT_DIAMETER = 20.0
COLLAR_OUTER_DIAMETER = 60.0
COLLAR_THICKNESS = 15.0
KNURL_HEIGHT = 1.0
KNURL_WIDTH = 2.0
KNURL_PITCH_DEG = 30.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_COUNTERBORE_DIAMETER = 10.0
SET_SCREW_COUNTERBORE_DEPTH = 4.0
OUTER_FILLET_RADIUS = 5.0

collar = s3d.revolve("Collar", [(10, 0), (30, 0), (30, 10), s3d.arc(center=(25, 10), r=5, start=0, end=90), (15, 15), s3d.arc(center=(15, 10), r=5, start=90, end=180), (10, 0)])
lug = s3d.at(s3d.cylinder("CounterboreLug", SET_SCREW_COUNTERBORE_DIAMETER, SET_SCREW_COUNTERBORE_DEPTH), x=30, z=-4)
s3d.join(collar, lug)
s3d.hole(collar, SET_SCREW_DIAMETER, on=s3d.Frame((30, 0, 15), normal=(0, -1, 0)), depth=15, cbore=(SET_SCREW_COUNTERBORE_DIAMETER, SET_SCREW_COUNTERBORE_DEPTH))
cutters = s3d.at(s3d.box("KnurlCutter", KNURL_WIDTH, COLLAR_THICKNESS, KNURL_HEIGHT), on=s3d.ring(12, 9.5))
s3d.cut(collar, cutters)
s3d.transform(collar, x=-2.5, z=4)

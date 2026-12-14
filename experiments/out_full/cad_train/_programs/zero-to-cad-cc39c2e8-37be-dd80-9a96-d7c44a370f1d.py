import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 6.0
BRACKET_DEPTH = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 8.0
HOLE_COUNT = 5
TOP_FILLET_RADIUS = 1.0
SIDE_CHAMFER = 0.5
RIB_WIDTH = 20.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 30.0
RIB_QUANTITY = 2

bracket = s3d.extrude("bracket", s3d.poly([(-39.0, -7.5), (35.0, -7.5), (41.0, 32.5), (-39.0, 32.5)]), BRACKET_DEPTH, on=s3d.Frame((0.0, 0.0, 2.0)))
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((-40.0, -22.5, 0.0)), s3d.Frame((-40.0, 7.5, 0.0))])
s3d.join(bracket, ribs)
s3d.hole(bracket, HOLE_DIAMETER, on=[s3d.Frame((35.0, -7.5, -14.0), normal=(40.0, -6.0, 0.0), up=(0.0, 0.0, 1.0)), s3d.Frame((35.0, -7.5, -6.0), normal=(40.0, -6.0, 0.0), up=(0.0, 0.0, 1.0)), s3d.Frame((35.0, -7.5, 2.0), normal=(40.0, -6.0, 0.0), up=(0.0, 0.0, 1.0)), s3d.Frame((35.0, -7.5, 10.0), normal=(40.0, -6.0, 0.0), up=(0.0, 0.0, 1.0)), s3d.Frame((35.0, -7.5, 18.0), normal=(40.0, -6.0, 0.0), up=(0.0, 0.0, 1.0))])
s3d.chamfer(bracket, SIDE_CHAMFER, angle=30)
s3d.chamfer(bracket, TOP_FILLET_RADIUS, angle=75)
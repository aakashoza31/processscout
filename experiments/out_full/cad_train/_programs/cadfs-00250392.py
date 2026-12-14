import sand3d as s3d

PLATE_LENGTH = 98.425
PLATE_WIDTH = 38.1
PLATE_THICKNESS = 9.525
RIB_THICKNESS = 9.525
RIB_HEIGHT = 44.45
HOLE_DIAMETER = 12.7

bracket = s3d.box("Bracket", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-30.1625, 0), (30.1625, 0)])
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), x=0.475, y=0, z=PLATE_THICKNESS)
s3d.hole(rib, HOLE_DIAMETER, on=s3d.Frame((0, 0, 25.4), normal=(1, 0, 0)))
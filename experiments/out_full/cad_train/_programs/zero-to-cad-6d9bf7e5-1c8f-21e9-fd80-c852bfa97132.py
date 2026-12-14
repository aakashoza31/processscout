import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
THICKNESS = 8.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
TRI_BASE = 30.0
TRI_HEIGHT = 20.0
FILLET_RADIUS = 3.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 9.0
RIB_SPACING = 15.0
CSK_ANGLE = 90.0
CSK_DIAMETER = 10.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS), z=RIB_HEIGHT)
triangle = s3d.at(s3d.extrude("Triangle cutter", s3d.poly([(-TRI_BASE / 2, 0), (TRI_BASE / 2, 0), (0, TRI_HEIGHT)]), THICKNESS + 2 * RIB_HEIGHT), z=-RIB_HEIGHT)
plate = s3d.cut(plate, triangle)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)], csk=(CSK_DIAMETER, CSK_ANGLE))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=-LENGTH / 2 + RIB_SPACING / 2 + RIB_SPACING * 1.5), z=0)
s3d.join(plate, ribs)
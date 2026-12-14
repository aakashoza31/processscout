import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 20.0
PLATE_THICKNESS = 4.0
TAB_WIDTH = 6.0
TAB_LENGTH = 30.0
TAB_THICKNESS = 4.0
HINGE_RADIUS = 1.0
WALL_THICKNESS = 0.8
SPRING_CUT_WIDTH = 4.0
SPRING_CUT_DEPTH = 2.5
SPRING_CUT_SPACING = 5.0
NUM_SPRING_CUTS = 3
HOLE_DIAMETER = 3.0
COUNTERBORE_DIAMETER = 5.0
COUNTERBORE_DEPTH = 2.5
CHAMFER = 0.3

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS), z=11)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-15, 0, 15)), s3d.Frame((15, 0, 15))], cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_THICKNESS, TAB_WIDTH, r=HINGE_RADIUS), TAB_LENGTH), x=4)
for z in [2.05, 7.05, 12.05]:
    cutter = s3d.at(s3d.box("spring cut", TAB_THICKNESS, SPRING_CUT_WIDTH, SPRING_CUT_DEPTH), x=4, z=z)
    s3d.cut(tab, cutter)
s3d.chamfer(tab, CHAMFER, edges="top")
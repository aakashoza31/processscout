import sand3d as s3d

LENGTH = 80.0
OUTER_DIA = 30.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 1.0
FILLET_RADIUS = 0.5
FLANGE_THICKNESS = 3.0
FLANGE_DIA = 40.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = WALL_THICKNESS
RIB_THICKNESS = WALL_THICKNESS
INNER_RADIUS = OUTER_DIA / 2 - WALL_THICKNESS
TUBE_CUT_DEPTH = LENGTH + WALL_THICKNESS * 2
HOLE_CUT_DEPTH = LENGTH + FLANGE_THICKNESS * 2 + WALL_THICKNESS * 2

body = s3d.at(s3d.tube("Tube", OUTER_DIA, 2 * INNER_RADIUS, LENGTH), z=LENGTH / 2)
s3d.soften(body, FILLET_RADIUS, angle=30)
lower_flange = s3d.at(s3d.cylinder("Lower flange", FLANGE_DIA, FLANGE_THICKNESS), z=LENGTH / 2)
upper_flange = s3d.at(s3d.cylinder("Upper flange", FLANGE_DIA, FLANGE_THICKNESS), z=LENGTH + LENGTH / 2)
s3d.join(body, lower_flange, upper_flange)
s3d.hole(body, MOUNT_HOLE_DIA, depth=HOLE_CUT_DEPTH, on=s3d.ring(4, MOUNT_HOLE_SPACING / 2).move(z=LENGTH / 2))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, LENGTH), x=OUTER_DIA / 2, z=0)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
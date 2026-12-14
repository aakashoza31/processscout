import sand3d as s3d

BRACKET_HEIGHT = 80.0
BRACKET_WIDTH = 40.0
PLATE_THICKNESS = 6.0
FLANGE_LENGTH = 30.0
FLANGE_THICKNESS = 12.0
GUSSET_THICKNESS = 6.0
GUSSET_HEIGHT = 30.0
HOLE_DIAMETER = 8.0
CBORE_DIAMETER = 12.0
CBORE_DEPTH = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 50.0
FILLET_RADIUS = 1.5

flange_width = BRACKET_WIDTH + 2 * FLANGE_LENGTH
plate = s3d.at(s3d.extrude("bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT), PLATE_THICKNESS), x=-3, z=43)
flange = s3d.at(s3d.extrude("flange", s3d.rect(flange_width, FLANGE_THICKNESS), PLATE_THICKNESS), x=-3, z=37)
s3d.join(plate, flange)
s3d.hole(plate, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
profile = s3d.poly([(43, 0), (-37, 0), (43, GUSSET_HEIGHT)])
gusset = s3d.extrude("gusset", profile, GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=flange_width / 2 - 3, y=0, z=43, ry=90)
s3d.join(plate, gusset)
s3d.chamfer(plate, FILLET_RADIUS, edges="side", angle=30)
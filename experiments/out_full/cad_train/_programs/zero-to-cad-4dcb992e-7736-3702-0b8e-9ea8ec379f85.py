import sand3d as s3d
LEG_LENGTH = 50.0
LEG_THICKNESS = 4.0
BRACE_WIDTH = 30.0
CLEARANCE_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_LENGTH = LEG_LENGTH - 2 * LEG_THICKNESS
brace = s3d.extrude("Brace", s3d.poly([(-25, -23.75), (25, -23.75), (25, -19.75), (-21, -19.75), (-21, 26.25), (-25, 26.25)], chamfer=CHAMFER_SIZE), BRACE_WIDTH)
s3d.hole(brace, CLEARANCE_HOLE_DIAMETER, on=(-23, -21.75))
rib = s3d.box("Rib", RIB_LENGTH, RIB_HEIGHT, RIB_WIDTH)
rib = s3d.at(rib, x=0, y=-23.75, z=BRACE_WIDTH / 2 - RIB_WIDTH / 2)
s3d.join(brace, rib)
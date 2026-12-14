import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 6.0
SLEEVE_DIAMETER = 20.0
SLEEVE_LENGTH = 30.0
TAP_HOLE_CLEARANCE = 8.0
CHAMFER_SIZE = 0.8
GUSSET_THICKNESS = 3.0
GUSSET_HEIGHT = 20.0
GUSSET_LENGTH = 40.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_CBORE_DIAMETER = 6.5
MOUNT_CBORE_DEPTH = 2.0
MOUNT_SPACING = 30.0
GUSSET_OVERLAP = 0.01

plate = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
front_left = s3d.Frame((-MOUNT_SPACING / 2, BASE_WIDTH / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
front_right = s3d.Frame((MOUNT_SPACING / 2, BASE_WIDTH / 2, BASE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[front_left, front_right], cbore=(MOUNT_CBORE_DIAMETER, MOUNT_CBORE_DEPTH))
s3d.hole(plate, TAP_HOLE_CLEARANCE, on=(-BASE_LENGTH / 4, 0, BASE_THICKNESS / 2))
sleeve = s3d.revolve("Sleeve", [(SLEEVE_DIAMETER / 2, BASE_THICKNESS - GUSSET_OVERLAP), (SLEEVE_DIAMETER / 2, BASE_THICKNESS + SLEEVE_LENGTH - CHAMFER_SIZE), (SLEEVE_DIAMETER / 2 - CHAMFER_SIZE, BASE_THICKNESS + SLEEVE_LENGTH)])
s3d.join(plate, sleeve)
gusset_profile = s3d.poly([(0, 0), (0, GUSSET_LENGTH), (-GUSSET_HEIGHT, GUSSET_LENGTH)])
gusset = s3d.extrude("Gusset", gusset_profile, GUSSET_THICKNESS)
gusset = s3d.at(gusset, on=s3d.Frame((BASE_LENGTH / 2 - GUSSET_OVERLAP * 10, 0, BASE_THICKNESS / 2), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.join(plate, gusset)
plate = s3d.transform(plate, x=-1.495, y=-7.5)
import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
GUSSET_BASE = 30.0
GUSSET_HEIGHT = 25.0
HOLE_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIA = 6.0
MOUNT_EDGE_OFFSET = 8.0
RIB_WIDTH = 10.0
RIB_LENGTH = PLATE_LENGTH * 0.6
RIB_THICKNESS = 2.0

UNION_OVERLAP = CHAMFER_DIST / 10.0
plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=2.0)
s3d.chamfer(plate, CHAMFER_DIST)
rib = s3d.box("underside rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS + UNION_OVERLAP)
s3d.join(plate, rib)
gusset_profile = s3d.poly([(-GUSSET_BASE / 2, 0), (GUSSET_BASE / 2, 0), (0, GUSSET_HEIGHT)])
gusset_frame = s3d.Frame((0, PLATE_WIDTH / 2 - UNION_OVERLAP, 2), normal=(0, 1, 0), up=(0, 0, 1))
gusset = s3d.extrude("triangular gusset", gusset_profile, PLATE_THICKNESS, on=gusset_frame)
s3d.join(plate, gusset)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_EDGE_OFFSET, 2 * MOUNT_EDGE_OFFSET).move(z=7))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.Frame((0, 0, 7)))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.Frame((0, 0, 7)), csk=(PLATE_THICKNESS, COUNTERSINK_ANGLE))
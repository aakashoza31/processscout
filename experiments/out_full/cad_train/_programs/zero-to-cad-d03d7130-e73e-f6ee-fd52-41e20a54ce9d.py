import sand3d as s3d

ARM_LENGTH = 80.0
OUTER_RADIUS = 20.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 3.0
CLEARANCE_DIAMETER = 6.0
CLEARANCE_OFFSET_Z = 30.0
CHAMFER_SIZE = 1.0

centre_shift = 2 + 0.0244
base = s3d.at(s3d.cylinder("Pivot arm", 2 * OUTER_RADIUS, RIB_HEIGHT), x=-centre_shift)
rib = s3d.extrude("External rib", s3d.poly([
    (OUTER_RADIUS - RIB_WIDTH / 2 - centre_shift, -RIB_THICKNESS / 2),
    (OUTER_RADIUS + RIB_WIDTH / 2 - centre_shift, -RIB_THICKNESS / 2),
    (OUTER_RADIUS + RIB_WIDTH / 2 - centre_shift, RIB_THICKNESS / 2 - CHAMFER_SIZE),
    (OUTER_RADIUS + RIB_WIDTH / 2 - CHAMFER_SIZE - centre_shift, RIB_THICKNESS / 2),
    (OUTER_RADIUS - RIB_WIDTH / 2 + CHAMFER_SIZE - centre_shift, RIB_THICKNESS / 2),
    (OUTER_RADIUS - RIB_WIDTH / 2 - centre_shift, RIB_THICKNESS / 2 - CHAMFER_SIZE),
]), RIB_HEIGHT)
s3d.join(base, rib)

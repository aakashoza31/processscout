import sand3d as s3d

BODY_LENGTH = 80.0
OUTER_DIAMETER = 60.0
CORE_DIAMETER = 40.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 12.0
INLET_CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 15.0

body = s3d.revolve("body", [(0, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, BODY_LENGTH - INLET_CHAMFER), (OUTER_DIAMETER / 2 - INLET_CHAMFER, BODY_LENGTH), (0, BODY_LENGTH)])

def rib(z):
    return s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=OUTER_DIAMETER / 2 - RIB_THICKNESS / 2, z=z)

ribs = [rib(15.0), rib(27.0), rib(39.0), rib(51.0), rib(63.0)]
s3d.join(body, ribs)
hole_x = OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=(hole_x, 0), depth=BODY_LENGTH)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=(-hole_x, 0), depth=BODY_LENGTH)
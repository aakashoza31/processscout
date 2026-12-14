import sand3d as s3d

SLEEVE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
PORT_DIAMETER = 4.0
PORT_SPACING = 20.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RIB_COUNT = int((SLEEVE_LENGTH - 10) / RIB_SPACING)
PORT_COUNT = int(SLEEVE_LENGTH / PORT_SPACING)
MID_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2
RIB_OUTER_RADIUS = OUTER_RADIUS + RIB_HEIGHT
START_Z = 5.0
PORT_START_Z = PORT_SPACING / 2


def rib(z):
    return s3d.at(s3d.cylinder("Ring rib", 2 * RIB_OUTER_RADIUS, RIB_WIDTH), z=z - RIB_WIDTH / 2)


body = s3d.tube("Sleeve", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, SLEEVE_LENGTH)
s3d.join(body, rib(START_Z), rib(START_Z + RIB_SPACING), rib(START_Z + 2 * RIB_SPACING), rib(START_Z + 3 * RIB_SPACING))
s3d.hole(body, PORT_DIAMETER, on=[
    s3d.Frame((0, 0, PORT_START_Z - MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + PORT_SPACING - MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + PORT_SPACING + MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + 2 * PORT_SPACING - MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + 2 * PORT_SPACING + MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + 3 * PORT_SPACING - MID_RADIUS), normal=(1, 0, 0)),
    s3d.Frame((0, 0, PORT_START_Z + 3 * PORT_SPACING + MID_RADIUS), normal=(1, 0, 0)),
])
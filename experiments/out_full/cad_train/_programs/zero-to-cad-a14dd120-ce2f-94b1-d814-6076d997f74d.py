import sand3d as s3d

INLET_LENGTH = 15
INLET_FILLET = 8
BODY_LENGTH = 80
BODY_RADIUS = 20
INLET_RADIUS = 8
CENTRAL_PASSAGE_RADIUS = 6
RIB_HEIGHT = 3
RIB_WIDTH = 5
RIB_POSITION_1 = 20
RIB_POSITION_2 = 40
RIB_POSITION_3 = 60
RIB_OUTER_RADIUS = BODY_RADIUS + RIB_HEIGHT

profile = s3d.poly([
    (0, 0),
    (0, INLET_LENGTH),
    (INLET_RADIUS, INLET_LENGTH),
    s3d.arc(center=(2.077, 21.884), r=INLET_FILLET, start=-59.3, end=8.1),
    (BODY_RADIUS, INLET_LENGTH + INLET_FILLET),
    (BODY_RADIUS, BODY_LENGTH),
    (0, BODY_LENGTH),
])
body = s3d.revolve("Body", profile)

def rib(z):
    return s3d.at(s3d.cylinder("Rib", 2 * RIB_OUTER_RADIUS, RIB_WIDTH), z=z)

s3d.join(body, rib(RIB_POSITION_1), rib(RIB_POSITION_2), rib(RIB_POSITION_3))
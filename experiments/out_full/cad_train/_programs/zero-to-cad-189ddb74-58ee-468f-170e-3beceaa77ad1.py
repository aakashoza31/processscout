import sand3d as s3d

HOUSING_RADIUS = 40.0
HOUSING_HEIGHT = 70.0
INLET_RADIUS = 25.0
INLET_HEIGHT = 30.0
PORT_RADIUS = 10.0
PORT_LENGTH = 30.0
GROOVE_RADIUS = 20.0
GROOVE_DEPTH = 5.0

housing = s3d.revolve("Housing", [(0, 0), (HOUSING_RADIUS, 0), (HOUSING_RADIUS, INLET_HEIGHT), s3d.arc(through=(HOUSING_RADIUS + 5, INLET_HEIGHT + 5), to=(INLET_RADIUS, INLET_HEIGHT + 10)), (INLET_RADIUS, HOUSING_HEIGHT), (0, HOUSING_HEIGHT)])
port = s3d.cylinder("PortCutter", 2 * PORT_RADIUS, PORT_LENGTH + 2)
port = s3d.at(port, x=-1, y=HOUSING_RADIUS - PORT_LENGTH / 2, z=INLET_HEIGHT + 12, ry=90)
s3d.cut(housing, port)
groove = s3d.cylinder("GrooveCutter", 2 * GROOVE_RADIUS, GROOVE_DEPTH + 2)
groove = s3d.at(groove, y=HOUSING_RADIUS + 1, z=INLET_HEIGHT + 12, rx=90)
s3d.cut(housing, groove)

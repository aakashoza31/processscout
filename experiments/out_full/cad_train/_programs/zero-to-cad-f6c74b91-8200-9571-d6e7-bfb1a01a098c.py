import sand3d as s3d
import math

OUTER_RADIUS = 30
BODY_LENGTH = 60
NECK_RADIUS = 12
NECK_LENGTH = 20
THICKNESS = 3
INNER_RADIUS = OUTER_RADIUS - THICKNESS
CORRUGATION_SPACING = 8
CORRUGATION_WIDTH = 2
CORRUGATION_DEPTH = 1
NUM_CORRUGATIONS = int(BODY_LENGTH / CORRUGATION_SPACING)
PORT_DIAMETER = 8
PORT_ANGLE = 45
PORT_LENGTH = OUTER_RADIUS * 2

body = s3d.cylinder("body", OUTER_RADIUS * 2, BODY_LENGTH)
taper = s3d.at(s3d.cone("taper", OUTER_RADIUS * 2, BODY_LENGTH, d2=NECK_RADIUS * 2), z=BODY_LENGTH / 2)

def rib(z):
    return s3d.at(s3d.cylinder("corrugation", (INNER_RADIUS - CORRUGATION_DEPTH) * 2, CORRUGATION_WIDTH), z=z)

s3d.join(body, taper, rib(35), rib(43), rib(51), rib(59), rib(67), rib(75), rib(83))
port_x = INNER_RADIUS * math.cos(math.radians(PORT_ANGLE))
port_y = INNER_RADIUS * math.sin(math.radians(PORT_ANGLE))
port = s3d.at(s3d.cylinder("port_tool", PORT_DIAMETER, PORT_LENGTH), x=port_x - PORT_LENGTH / 2, y=port_y, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, port)
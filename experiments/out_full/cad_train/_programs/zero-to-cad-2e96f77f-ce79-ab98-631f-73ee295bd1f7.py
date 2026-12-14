import sand3d as s3d

R_BODY = 45.0
L_BODY = 20.0
R_CHANNEL_PATH = 30.0
T_CHANNEL = 6.0
W_CHANNEL = 8.0
R_BOSS = 10.0
H_BOSS = 12.0
R_SENSOR = 5.0
H_SENSOR = 8.0
OUTER_FILLET = 2.0
R_PORT = 4.0
L_PORT = 2 * R_BODY + 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 4.0

body = s3d.at(s3d.cylinder("body", 2 * R_BODY, L_BODY), z=RIB_HEIGHT / 2)
s3d.fillet(body, OUTER_FILLET, edges="top bottom")
channel = s3d.tube("channel cutter", 2 * (R_CHANNEL_PATH + T_CHANNEL / 2), 2 * (R_CHANNEL_PATH - T_CHANNEL / 2), W_CHANNEL)
s3d.cut(body, s3d.at(channel, z=0))
port = s3d.cylinder("port cutter", 2 * R_PORT, L_PORT)
port = s3d.at(port, x=0, y=R_CHANNEL_PATH + T_CHANNEL / 2 + (R_BODY - (R_CHANNEL_PATH + T_CHANNEL / 2)) / 2, z=RIB_HEIGHT / 2, ry=90)
s3d.cut(body, port)
rib = s3d.tube("rib", 2 * (R_BODY - RIB_OFFSET), 2 * (R_BODY - RIB_OFFSET - RIB_THICKNESS), RIB_HEIGHT)
s3d.join(body, rib)
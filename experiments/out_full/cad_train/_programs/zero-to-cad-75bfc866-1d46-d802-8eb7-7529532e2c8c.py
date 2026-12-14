import sand3d as s3d
HANDLE_LENGTH = 80.0
RADIUS_START = 12.0
RADIUS_END = 20.0
CENTER_OFFSET = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 2.0
FILLET_RADIUS = 2.0

body = s3d.loft("HandleBody",
    s3d.at(s3d.circle(2 * RADIUS_START), x=-CENTER_OFFSET / 2),
    s3d.at(s3d.circle(2 * RADIUS_END), x=CENTER_OFFSET / 2, z=HANDLE_LENGTH))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, HANDLE_LENGTH), x=RADIUS_START + RIB_WIDTH / 2 - CENTER_OFFSET / 2)
s3d.join(body, rib)
s3d.fillet(body, FILLET_RADIUS, edges="start end")
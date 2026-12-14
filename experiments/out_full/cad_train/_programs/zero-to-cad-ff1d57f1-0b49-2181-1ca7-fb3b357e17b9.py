import sand3d as s3d

RAIL_LENGTH = 80.0
CIRC_RADIUS = 10.0
OVAL_WIDTH = 14.0
OVAL_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
CORNER_FILLET = 2.0
EDGE_FILLET = 1.0

rail = s3d.loft("rail",
    s3d.at(s3d.circle(2 * CIRC_RADIUS), z=0),
    s3d.at(s3d.rect(2 * OVAL_WIDTH, 2 * OVAL_HEIGHT, r=CORNER_FILLET), z=RAIL_LENGTH))
rail = s3d.fillet(rail, EDGE_FILLET, edges="start end")
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS + EDGE_FILLET / 10), z=RAIL_LENGTH - EDGE_FILLET / 10)
s3d.join(rail, rib)
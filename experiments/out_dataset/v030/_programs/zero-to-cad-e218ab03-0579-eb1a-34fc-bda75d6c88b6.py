import sand3d as s3d

HEX_DIA = 60
BASE_HEIGHT = 15
TOP_RADIUS = 30
TOP_HEIGHT = 25
TOTAL_HEIGHT = BASE_HEIGHT + TOP_HEIGHT
RIB_CYL_RADIUS = 3
RIB_OFFSET = HEX_DIA / 2 - RIB_CYL_RADIUS - 2
RIB_CYL_HEIGHT = TOTAL_HEIGHT
SPRING_HOLE_DIA = 12
SPRING_HOLE_DEPTH = 15
CHAMFER_DIST = 1

body = s3d.loft("HandleBody", s3d.at(s3d.polygon(6, HEX_DIA), z=0), s3d.at(s3d.circle(TOP_RADIUS * 2), z=TOP_HEIGHT))
ribs = s3d.at(s3d.cylinder("Rib", RIB_CYL_RADIUS * 2, RIB_CYL_HEIGHT), on=s3d.ring(6, RIB_OFFSET))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DIST, edges="Rib.top")
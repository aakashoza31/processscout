import sand3d as s3d

OUTER_DIA = 80
INNER_DIA = 70
HEIGHT = 30
RIB_THICKNESS = 2
RIB_WIDTH = 6
RIB_HEIGHT = 10
RIB_COUNT = 6
CHAMFER_DISTANCE = 2

cap = s3d.tube("cap", OUTER_DIA, INNER_DIA, HEIGHT)
s3d.chamfer(cap, CHAMFER_DISTANCE, edges="top bottom")
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, z=(HEIGHT - RIB_HEIGHT) / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_DIA / 2 - RIB_THICKNESS / 2))
s3d.join(cap, ribs)
import sand3d as s3d

OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 4
RIB_HEIGHT = 5
RIB_WIDTH = 4
RIB_THICKNESS = 8
RIB_COUNT = 12
VENT_DIAMETER = 20
CHAMFER_SIZE = 1
RIB_OVERLAP = 0.5

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.hole(cap, VENT_DIAMETER)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_WIDTH)
rib = s3d.at(rib, x=OUTER_DIAMETER / 2 - RIB_OVERLAP + RIB_THICKNESS / 2, z=RIB_WIDTH / 2 + RIB_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(cap, ribs)
import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 20.0
CORNER_RADIUS = 4.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = CAP_HEIGHT - WALL_THICKNESS - 2.0
profile = [(35, 0), (40, 0), (40, 18), (38, 20), (37.97, 16.52), (37.86, 17.04), (37.66, 17.53), (37.38, 18)] + [(37, 18.46), (36.52, 18.83), (36, 19.2), (35.53, 19.66), (35, 20), (0, 20), (0, 15), (35, 15)]
cap = s3d.revolve("Cap", profile)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(4, 33), z=6)
s3d.join(cap, ribs)
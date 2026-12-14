import sand3d as s3d

OUTER_DIAMETER = 80
BASE_THICKNESS = 6
WALL_THICKNESS = 2
CENTRAL_CUTOUT_DIAMETER = 30
RIB_COUNT = 8
RIB_WIDTH = 8
RIB_HEIGHT = 4
RIB_THICKNESS = 3
RIB_EXTENSION = 5
EDGE_BEVEL = 1

base = s3d.revolve("base", [(39, 0), (40, 1), (40, 5), (39, 6), (16, 6), (15, 5), (15, 1), (16, 0)])
ribs = s3d.at(s3d.extrude("ribs", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, 33).move(z=6))
s3d.join(base, ribs)
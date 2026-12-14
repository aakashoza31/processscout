import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 8.0
LEG_HEIGHT = 20.0
LEG_THICKNESS = 4.0
LEG_LENGTH = 25.0
RIB_COUNT = 3
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
EDGE_CHAMFER = 0.5

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
legs = s3d.at(s3d.box("leg", LEG_THICKNESS, LEG_LENGTH, LEG_HEIGHT), on=s3d.grid(1, 2, 0, BASE_DEPTH + LEG_LENGTH).move(z=0))
s3d.at(legs, z=0)
ribs = s3d.at(s3d.box("rib", BASE_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, RIB_COUNT, 0, (BASE_DEPTH - (RIB_COUNT + 1) * RIB_THICKNESS) / (RIB_COUNT + 1) + RIB_THICKNESS).move(y=0))
s3d.join(base, legs, ribs)
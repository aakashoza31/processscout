import sand3d as s3d

KNOB_DIAMETER = 60
KNOB_HEIGHT = 30
WALL_THICKNESS = 2
BORE_DIAMETER = 12
RIB_WIDTH = 4
RIB_HEIGHT = 22
RIB_DEPTH = 3
RIB_COUNT = 12
RIB_FILLET = 0.5
RIB_OVERLAP = 0.2

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
body = s3d.at(body, z=WALL_THICKNESS)
s3d.hole(body, BORE_DIAMETER)
rib = s3d.box("Rib", RIB_DEPTH, RIB_HEIGHT, RIB_WIDTH)
rib = s3d.fillet(rib, RIB_FILLET, edges="all")
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, KNOB_DIAMETER / 2 - RIB_OVERLAP + RIB_DEPTH / 2))
s3d.join(body, ribs)
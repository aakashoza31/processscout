import sand3d as s3d

HEX_DIAMETER = 80
HEIGHT = 30
CHAMFER = 1
RIB_WIDTH = 8
RIB_DEPTH = 8
RIB_HEIGHT = 4

base = s3d.extrude("base", s3d.polygon(6, HEX_DIAMETER), HEIGHT)
s3d.chamfer(base, CHAMFER, edges="side")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(3, 1, 20), z=HEIGHT)
s3d.join(base, ribs)
import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
BORE_DIAMETER = 20.0
KEY_WIDTH = 8.0
KEY_DEPTH = 4.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_COUNT = 12
RIM_FILLET = 1.0
CHAMFER_DIM = 0.8

pulley = s3d.cylinder("Pulley", PULLEY_DIAMETER, PULLEY_WIDTH)
s3d.hole(pulley, BORE_DIAMETER)
keyway = s3d.at(s3d.box("keyway", KEY_WIDTH, KEY_DEPTH, PULLEY_WIDTH), x=BORE_DIAMETER / 2 - KEY_DEPTH / 2)
s3d.cut(pulley, keyway)
s3d.fillet(pulley, RIM_FILLET, edges="keyway.side")
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PULLEY_WIDTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, PULLEY_DIAMETER / 2 + RIB_HEIGHT / 2))
s3d.join(pulley, ribs)
s3d.chamfer(pulley, CHAMFER_DIM, edges="top bottom", angle=45)
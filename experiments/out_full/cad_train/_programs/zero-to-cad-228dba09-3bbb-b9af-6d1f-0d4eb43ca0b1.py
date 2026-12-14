import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 4.0
RIB_WIDTH = 3
RIB_HEIGHT = 4

pulley = s3d.cylinder("pulley", PULLEY_DIAMETER, PULLEY_WIDTH)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PULLEY_WIDTH), x=PULLEY_DIAMETER / 2)
s3d.join(pulley, rib)
groove = s3d.at(s3d.box("groove", GROOVE_WIDTH, PULLEY_WIDTH, GROOVE_DEPTH), x=PULLEY_DIAMETER / 2 - GROOVE_DEPTH / 2)
s3d.cut(pulley, groove)
import sand3d as s3d

OUTER_RADIUS = 30.0
THICKNESS = 2.0
HEIGHT = 20.0
BARB_WIDTH = 6.0
BARB_HEIGHT = 4.0
OPENING_DIAMETER = 12.0
CHAMFER = 0.5
RIB_THICKNESS = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
RIB_OFFSET = 5.0

inner_radius = OUTER_RADIUS - THICKNESS
shell = s3d.revolve("shell", [(inner_radius, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, HEIGHT - CHAMFER), (OUTER_RADIUS - CHAMFER, HEIGHT), (inner_radius + CHAMFER, HEIGHT), (inner_radius, HEIGHT - CHAMFER)])
barb_cutter = s3d.at(s3d.box("barb_cutter", THICKNESS, BARB_WIDTH, BARB_HEIGHT + CHAMFER), x=inner_radius, y=0, z=HEIGHT - BARB_HEIGHT)
s3d.cut(shell, barb_cutter)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=inner_radius, y=0, z=HEIGHT)
s3d.join(shell, rib)
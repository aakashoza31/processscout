import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
HEIGHT = 20.0
INNER_WIDTH = 30.0
INNER_DEPTH = 20.0
SLOT_OFFSET_X = 10.0
SLOT_OFFSET_Y = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 10.0
GROOVE_OFFSET_X = 30.0
CLEARANCE_DIAMETER = 6.0
ENTRANCE_CHAMFER = 1.0
RIB_WIDTH = 20.0
RIB_DEPTH = 10.0
RIB_HEIGHT = 2.0

outer = s3d.at(s3d.box("Socket", OUTER_WIDTH, OUTER_DEPTH, HEIGHT), x=-OUTER_WIDTH / 2, y=-OUTER_DEPTH / 2)
extension = s3d.at(s3d.box("Outline extension", INNER_WIDTH, INNER_DEPTH, HEIGHT), x=-INNER_WIDTH / 2 + SLOT_OFFSET_X, y=-INNER_DEPTH / 2 + SLOT_OFFSET_Y)
s3d.join(outer, extension)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(outer, rib)
s3d.hole(outer, CLEARANCE_DIAMETER, on=(0, 0))
s3d.chamfer(outer, ENTRANCE_CHAMFER, edges="top", angle=45)
import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
HEX_RADIUS_OUTER = 30.0
HEX_RADIUS_INNER = 20.0
HEX_FRAME_HEIGHT = 8.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 6
HOLE_CIRCLE_RADIUS = 25.0
CHAMFER_DIST = 0.8
base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side", angle=1)
outer = s3d.extrude("hex frame", s3d.polygon(6, HEX_RADIUS_OUTER), HEX_FRAME_HEIGHT, on=base.face("top"))
s3d.join(base, outer)
inner = s3d.extrude("hex opening cutter", s3d.polygon(6, HEX_RADIUS_INNER), HEX_FRAME_HEIGHT, on=base.face("top"))
s3d.cut(base, inner)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_LENGTH, RIB_HEIGHT), z=BASE_THICKNESS + HEX_FRAME_HEIGHT)
s3d.join(base, rib)
slot = s3d.at(s3d.box("rib opening", RIB_WIDTH - 2, BASE_LENGTH - 20, RIB_HEIGHT + 2), z=BASE_THICKNESS + HEX_FRAME_HEIGHT)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
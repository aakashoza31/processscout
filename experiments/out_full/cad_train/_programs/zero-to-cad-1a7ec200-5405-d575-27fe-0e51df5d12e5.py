import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 80.0
BASE_THICKNESS = 10.0
CENTRAL_CLEARANCE_DIAMETER = 20.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
POCKET_CUT_DEPTH = 6.0
RIB_WIDTH = 6.0
RIB_OFFSET = 10.0
CHAMFER_DIST = 1.0
M4_DIA = 4.0
HOLE_OFFSET = 30.0

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.cut(base, s3d.box("Central slot cutter", CENTRAL_CLEARANCE_DIAMETER, 10.0, BASE_THICKNESS))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_CUT_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER_DIST, edges="side")

rib_length = BASE_DEPTH - 2 * RIB_OFFSET
rib_position = BASE_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib = s3d.box("Rib", RIB_WIDTH, rib_length, BASE_THICKNESS)
ribs = [s3d.at(rib, x=-rib_position, z=BASE_THICKNESS / 2), s3d.at(s3d.copy(rib), x=rib_position, z=BASE_THICKNESS / 2)]
transverse = s3d.box("Transverse rib", rib_length, RIB_WIDTH, BASE_THICKNESS)
ribs += [s3d.at(transverse, y=-rib_position, z=BASE_THICKNESS / 2), s3d.at(s3d.copy(transverse), y=rib_position, z=BASE_THICKNESS / 2)]
s3d.join(base, ribs)

s3d.hole(base, M4_DIA, on=[(0, 0)] + s3d.ring(4, HOLE_OFFSET) + s3d.ring(4, HOLE_OFFSET / 1.4142, start=45))
import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 8.0
RIM_THICKNESS = 3.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 20.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 40.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 4.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 10.0

RIM_INNER_LENGTH = BASE_LENGTH - 2 * RIM_THICKNESS
RIM_INNER_WIDTH = BASE_WIDTH - 2 * RIM_THICKNESS
RIB_LENGTH = BASE_WIDTH - 2 * RIB_OFFSET
RIB_HEIGHT = BASE_WIDTH - 2 * RIB_OFFSET
BASE_BOTTOM = RIB_HEIGHT / 2 - BASE_THICKNESS - RIM_HEIGHT / 2
BASE_TOP = BASE_BOTTOM + BASE_THICKNESS

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS), z=BASE_BOTTOM)
rim_outer = s3d.extrude("rim outer", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), RIM_HEIGHT)
rim_inner = s3d.extrude("rim opening", s3d.rect(RIM_INNER_LENGTH, RIM_INNER_WIDTH, chamfer=CHAMFER_SIZE), RIM_HEIGHT)
rim = s3d.at(s3d.cut(rim_outer, rim_inner), z=BASE_TOP)
s3d.join(base, rim)
pocket_tool = s3d.at(s3d.extrude("pocket tool", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH), z=BASE_TOP - POCKET_DEPTH)
s3d.cut(base, pocket_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), x=BASE_LENGTH / 2 + RIB_THICKNESS / 2)
rib_mirror = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, rib_mirror)
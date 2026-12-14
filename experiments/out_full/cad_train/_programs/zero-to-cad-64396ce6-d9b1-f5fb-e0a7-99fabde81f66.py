import sand3d as s3d
BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 20.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 12.0
SLOT_CENTER_Y = 0.0
SLOT_CENTER_Z = 4.0
HOLE_DIA = 4.5
CHAMFER_DIST = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_DIST), BASE_HEIGHT)
s3d.hole(base, HOLE_DIA)
slot_tool = s3d.at(s3d.box("slot cutter", BASE_HEIGHT * 2, SLOT_WIDTH, SLOT_HEIGHT), y=SLOT_CENTER_Y, z=BASE_HEIGHT / 2 + SLOT_CENTER_Z)
s3d.cut(base, slot_tool)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 2, 0, RIB_SPACING).move(y=-3), z=BASE_HEIGHT - 0.1)
s3d.join(base, ribs)
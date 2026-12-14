import sand3d as s3d

BASE_RADIUS = 30.0
RIM_RADIUS = 38.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 8.0
CHAMFER_SIZE = 0.5
CENTRAL_HOLE_DIA = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SCREW_HOLE_DIA = 5.0

outer = s3d.polygon(6, RIM_RADIUS)
inner = s3d.polygon(6, BASE_RADIUS)
base = s3d.extrude("base", outer, BASE_THICKNESS)
rim = s3d.extrude("rim", outer, RIM_HEIGHT)
inner_tool = s3d.extrude("inner rim tool", inner, RIM_HEIGHT)
s3d.cut(rim, inner_tool)
part = s3d.join(base, rim)
center_tool = s3d.at(s3d.cylinder("center cutter", CENTRAL_HOLE_DIA, BASE_THICKNESS + RIM_HEIGHT + BASE_THICKNESS), z=-BASE_THICKNESS)
s3d.cut(part, center_tool)
slots = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + RIM_HEIGHT + BASE_THICKNESS)
s3d.cut(part, s3d.at(slots, y=BASE_RADIUS / 2, z=-BASE_THICKNESS), s3d.at(s3d.copy(slots), y=-BASE_RADIUS / 2, z=-BASE_THICKNESS))

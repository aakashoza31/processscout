import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
BASE_CHAMFER = 1.0
FRAME_HEIGHT = 12.0
OUTER_HEX_DIA = 50.0
INNER_HEX_DIA = 38.0
FRAME_CHAMFER = 0.8
TAP_HOLE_DIA = 6.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 20.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=BASE_CHAMFER), BASE_THICKNESS)
outer_frame = s3d.extrude("Frame", s3d.polygon(6, OUTER_HEX_DIA), FRAME_HEIGHT)
outer_frame = s3d.at(outer_frame, z=BASE_THICKNESS)
s3d.join(base, outer_frame)
s3d.hole(base, TAP_HOLE_DIA)
inner_profile = s3d.polygon(6, INNER_HEX_DIA)
inner_tool = s3d.extrude("Inner cavity", inner_profile, FRAME_HEIGHT + FRAME_CHAMFER)
inner_tool = s3d.at(inner_tool, z=BASE_THICKNESS)
s3d.cut(base, inner_tool)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET))
s3d.join(base, ribs)
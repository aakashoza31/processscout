import sand3d as s3d

GEAR_ROOT_RADIUS = 35.0
GEAR_OUTER_RADIUS = 45.0
CROWN_RADIUS = 6.0
GEAR_WIDTH = 12.0
BORE_RADIUS = 10.0
KEY_DEPTH = 4.0
KEY_WIDTH = GEAR_WIDTH * 0.8
GROOVE_DEPTH = 2.0
GROOVE_OUTER_OFFSET = 2.0
OUTER_CHAMFER = 1.0
BORE_CHAMFER = 0.5

body = s3d.revolve("GearBody", [(GEAR_ROOT_RADIUS, -GEAR_WIDTH/2), (GEAR_OUTER_RADIUS, -GEAR_WIDTH/2), s3d.arc(center=(GEAR_OUTER_RADIUS, 0), r=CROWN_RADIUS, start=-90, end=90), (GEAR_ROOT_RADIUS, GEAR_WIDTH/2)])
body = s3d.transform(body, z=GEAR_WIDTH/2)
bore = s3d.at(s3d.cylinder("bore cutter", BORE_RADIUS*2, GEAR_WIDTH*2), rx=90, y=-GEAR_WIDTH, z=GEAR_WIDTH/2)
body = s3d.cut(body, bore)
groove_outer_radius = GEAR_OUTER_RADIUS-GROOVE_OUTER_OFFSET
groove_inner_radius = groove_outer_radius-GROOVE_DEPTH
groove_outer = s3d.at(s3d.cylinder("groove outer", groove_outer_radius*2, GEAR_WIDTH*2), rx=90, y=-GEAR_WIDTH, z=GEAR_WIDTH/2)
groove_inner = s3d.at(s3d.cylinder("groove inner", groove_inner_radius*2, GEAR_WIDTH*2+2), rx=90, y=-GEAR_WIDTH, z=GEAR_WIDTH/2)
groove_tool = s3d.cut(groove_outer, groove_inner)
body = s3d.cut(body, groove_tool)
s3d.chamfer(body, BORE_CHAMFER, angle=30)
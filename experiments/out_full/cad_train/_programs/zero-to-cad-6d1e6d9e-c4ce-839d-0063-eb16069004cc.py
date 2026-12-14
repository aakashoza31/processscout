import sand3d as s3d
D = 79.84
T = 15
BORE = 40
SLOT_W = 5
OUTER_CUT_L = 9
INNER_CUT_L = 6
plate = s3d.extrude("plate", s3d.circle(D), T)
s3d.hole(plate, BORE)
outer_tool = s3d.extrude("outer_slot", s3d.rect(OUTER_CUT_L, SLOT_W), T + 2)
outer_tool = s3d.at(outer_tool, z=-1)
s3d.cut(plate, s3d.at(s3d.copy(outer_tool), on=s3d.ring(4, D / 2 - 2)), outer_tool)
inner_tool = s3d.extrude("inner_notch", s3d.rect(INNER_CUT_L, SLOT_W), T + 2)
inner_tool = s3d.at(inner_tool, z=-1)
s3d.cut(plate, s3d.at(inner_tool, on=s3d.ring(4, BORE / 2)))
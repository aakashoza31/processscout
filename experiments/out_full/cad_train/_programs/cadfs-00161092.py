import sand3d as s3d
OVERALL_WIDTH = 2850.36
OVERALL_HEIGHT = 2473.325
RAIL_THICKNESS = 19.05
MEMBER_THICKNESS = 19.05
DEPTH = 61.9125

s3d.units("m")
frame = s3d.box("frame", OVERALL_WIDTH, RAIL_THICKNESS, DEPTH)
frame = s3d.at(frame, y=RAIL_THICKNESS / 2)
top = s3d.box("top rail", OVERALL_WIDTH, RAIL_THICKNESS, DEPTH)
top = s3d.at(top, y=OVERALL_HEIGHT - RAIL_THICKNESS / 2)
left = s3d.box("left member", MEMBER_THICKNESS, OVERALL_HEIGHT, DEPTH)
left = s3d.at(left, x=-(OVERALL_WIDTH - MEMBER_THICKNESS) / 2, y=OVERALL_HEIGHT / 2)
right = s3d.box("right member", MEMBER_THICKNESS, OVERALL_HEIGHT, DEPTH)
right = s3d.at(right, x=(OVERALL_WIDTH - MEMBER_THICKNESS) / 2, y=OVERALL_HEIGHT / 2)
inner1 = s3d.box("inner member 1", MEMBER_THICKNESS, OVERALL_HEIGHT, DEPTH)
inner1 = s3d.at(inner1, x=930.275 + MEMBER_THICKNESS / 2 - OVERALL_WIDTH / 2, y=OVERALL_HEIGHT / 2)
inner2 = s3d.box("inner member 2", MEMBER_THICKNESS, OVERALL_HEIGHT, DEPTH)
inner2 = s3d.at(inner2, x=1901.03 + MEMBER_THICKNESS / 2 - OVERALL_WIDTH / 2, y=OVERALL_HEIGHT / 2)
s3d.join(frame, top, left, right, inner1, inner2)
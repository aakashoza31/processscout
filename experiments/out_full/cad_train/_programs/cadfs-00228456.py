import sand3d as s3d

WIDTH = 618.75
HEIGHT = 833.4375
DEPTH = 190.5
MEMBER = 25.4
OPENING_WIDTH = WIDTH - 2 * MEMBER
OPENING_HEIGHT = HEIGHT - 2 * MEMBER
INNER_OFFSET = 151.765

frame = s3d.box("frame", WIDTH, MEMBER, DEPTH)
s3d.at(frame, y=-HEIGHT / 2 + MEMBER / 2, z=0, anchor="center")
top = s3d.at(s3d.box("top rail", WIDTH, MEMBER, DEPTH), y=HEIGHT / 2 - MEMBER / 2, z=0, anchor="center")
left = s3d.at(s3d.box("left stile", MEMBER, HEIGHT, DEPTH), x=-WIDTH / 2 + MEMBER / 2, z=0, anchor="center")
right = s3d.at(s3d.box("right stile", MEMBER, HEIGHT, DEPTH), x=WIDTH / 2 - MEMBER / 2, z=0, anchor="center")
inner_left = s3d.at(s3d.box("inner stile", MEMBER, OPENING_HEIGHT, DEPTH), x=-INNER_OFFSET, z=0, anchor="center")
inner_right = s3d.at(s3d.box("inner stile", MEMBER, OPENING_HEIGHT, DEPTH), x=INNER_OFFSET, z=0, anchor="center")
low = -HEIGHT / 2 + MEMBER + 12.7
high = HEIGHT / 2 - MEMBER - 12.7
cross_low = s3d.at(s3d.box("cross rail", OPENING_WIDTH, MEMBER, MEMBER), y=low, z=0, anchor="center")
cross_high = s3d.at(s3d.box("cross rail", OPENING_WIDTH, MEMBER, MEMBER), y=high, z=0, anchor="center")
s3d.join(frame, top, left, right, inner_left, inner_right, cross_low, cross_high)
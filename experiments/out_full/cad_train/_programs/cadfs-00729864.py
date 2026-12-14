import sand3d as s3d

OUTER_RADIUS = 93.04
OUTER_CENTER_Y = -2.79
RIM_INNER_RADIUS = 80.99
HUB_RADIUS = 26.64
BORE_RADIUS = 12.09
LEFT_TOP_X = -79.89
LEFT_BOTTOM_X = -80.76
LEFT_TOP_Y = 13.35
LEFT_BOTTOM_Y = -6.18
RIGHT_TOP_X = 79.89
RIGHT_BOTTOM_X = 80.7
RIGHT_TOP_Y = 14.33
RIGHT_BOTTOM_Y = -6.9
EXTRUSION_OFFSET = 25.4
THICKNESS = 18.796

outer = s3d.cylinder("wheel", OUTER_RADIUS * 2, THICKNESS)
inner = s3d.at(s3d.cylinder("inner cut", RIM_INNER_RADIUS * 2, THICKNESS), z=0)
s3d.cut(outer, inner)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, THICKNESS)
s3d.join(outer, hub)
spoke_profile = s3d.poly([(LEFT_BOTTOM_X, LEFT_BOTTOM_Y - OUTER_CENTER_Y), (RIGHT_BOTTOM_X, RIGHT_BOTTOM_Y - OUTER_CENTER_Y), (RIGHT_TOP_X, RIGHT_TOP_Y - OUTER_CENTER_Y), (LEFT_TOP_X, LEFT_TOP_Y - OUTER_CENTER_Y)])
spoke = s3d.extrude("spoke", spoke_profile, THICKNESS)
s3d.join(outer, spoke)
s3d.hole(outer, BORE_RADIUS * 2)

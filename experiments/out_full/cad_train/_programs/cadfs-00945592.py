import sand3d as s3d
LEFT_X = -23.53
WEB_X = -15.91
RIGHT_WEB_X = 0.0
RAIL_X = 7.62
BOTTOM = -26.67
RAIL_BOTTOM = -11.43
WEB_LOWER = 0.0
WEB_UPPER = 13.97
TOP = 25.4
LEFT_BOTTOM = -19.05
LENGTH = 127.0
OFFSET = 25.4

plate = s3d.extrude("LeftPlate", s3d.poly([(LEFT_X, LEFT_BOTTOM), (WEB_X, LEFT_BOTTOM), (WEB_X, TOP), (LEFT_X, TOP)]), LENGTH)
rail = s3d.extrude("Rail", s3d.poly([(RIGHT_WEB_X, BOTTOM), (RAIL_X, BOTTOM), (RAIL_X, TOP), (RIGHT_WEB_X, TOP)]), LENGTH)
web_a = s3d.extrude("WebA", s3d.poly([(WEB_X, WEB_UPPER), (RIGHT_WEB_X, RAIL_BOTTOM), (RIGHT_WEB_X, WEB_LOWER)]), LENGTH)
web_b = s3d.extrude("WebB", s3d.poly([(WEB_X, RAIL_BOTTOM), (RIGHT_WEB_X, WEB_LOWER), (WEB_X, WEB_UPPER)]), LENGTH)
s3d.join(plate, rail, web_a, web_b)
s3d.at(plate, rx=90, x=-(LEFT_X + RAIL_X) / 2, y=LENGTH / 2, z=-(TOP + BOTTOM) / 2)
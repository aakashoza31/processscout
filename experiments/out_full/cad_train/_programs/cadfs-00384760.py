import sand3d as s3d

OUTER_LEFT = -61.04
OUTER_RIGHT = 52.28
OUTER_BOTTOM = -3.81
OUTER_TOP = 130.81
OUTER_SHOULDER_X = 32.73
OUTER_SLOPE_Y = 120.82
INNER_LEFT = -57.23
INNER_RIGHT = 48.47
INNER_BOTTOM = 0.0
INNER_TOP = 127.0
INNER_SHOULDER_X = 31.82
INNER_SLOPE_Y = 118.49
LENGTH = 127.0
HOLE_X = -29.87
HOLE_Z = -25.04
HOLE_RADIUS = 17.61
HOLE_DEPTH = 25.4

x_offset = (OUTER_LEFT + OUTER_RIGHT) / 2
z_offset = LENGTH / 2
outer = s3d.poly([(OUTER_LEFT - x_offset, 0), (OUTER_RIGHT - x_offset, 0), (OUTER_RIGHT - x_offset, OUTER_SLOPE_Y - OUTER_BOTTOM), (OUTER_SHOULDER_X - x_offset, OUTER_TOP - OUTER_BOTTOM), (OUTER_LEFT - x_offset, OUTER_TOP - OUTER_BOTTOM)])
inner = s3d.poly([(INNER_LEFT - x_offset, INNER_BOTTOM - OUTER_BOTTOM), (INNER_RIGHT - x_offset, INNER_BOTTOM - OUTER_BOTTOM), (INNER_RIGHT - x_offset, INNER_SLOPE_Y - OUTER_BOTTOM), (INNER_SHOULDER_X - x_offset, INNER_TOP - OUTER_BOTTOM), (INNER_LEFT - x_offset, INNER_TOP - OUTER_BOTTOM)])
body = s3d.extrude("Body", outer, LENGTH)
cavity = s3d.extrude("Cavity", inner, LENGTH)
s3d.cut(body, cavity)
hole_tool = s3d.cylinder("Top hole tool", HOLE_RADIUS * 2, HOLE_DEPTH)
hole_tool = s3d.at(hole_tool, x=HOLE_X - x_offset, y=OUTER_TOP - OUTER_BOTTOM, z=HOLE_Z + z_offset, rx=90)
s3d.cut(body, hole_tool)
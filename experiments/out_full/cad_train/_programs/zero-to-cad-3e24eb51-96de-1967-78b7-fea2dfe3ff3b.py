import sand3d as s3d

OUTER_DIAMETER = 80.0
OUTER_HEIGHT = 30.0
INNER_DIAMETER = 60.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 8.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_DEPTH = 10.0
FILLET_RADIUS = 0.5

body = s3d.cylinder("XMountSocket", OUTER_DIAMETER, OUTER_HEIGHT)

def ribbed_bore_section(z):
    profile = s3d.poly([(0, 0), (INNER_DIAMETER / 2 + RIB_THICKNESS, 0), (INNER_DIAMETER / 2 + RIB_THICKNESS, RIB_HEIGHT), (INNER_DIAMETER / 2, RIB_HEIGHT + FILLET_RADIUS), (INNER_DIAMETER / 2, RIB_SPACING - FILLET_RADIUS), (INNER_DIAMETER / 2 + RIB_THICKNESS, RIB_SPACING), (0, RIB_SPACING)])
    return s3d.at(s3d.revolve("ribbed bore section", profile), z=z)

s3d.cut(body, ribbed_bore_section(0), ribbed_bore_section(RIB_SPACING), ribbed_bore_section(2 * RIB_SPACING), ribbed_bore_section(3 * RIB_SPACING))
upper_bore = s3d.cylinder("upper bore", INNER_DIAMETER, OUTER_HEIGHT - 3 * RIB_SPACING)
s3d.cut(body, s3d.at(upper_bore, z=3 * RIB_SPACING))
screw_tool = s3d.at(s3d.cylinder("set screw cutter", SET_SCREW_DIAMETER, SET_SCREW_DEPTH), x=OUTER_DIAMETER / 2 - SET_SCREW_DEPTH / 2, y=0, z=OUTER_HEIGHT / 2, ry=90)
s3d.cut(body, screw_tool)

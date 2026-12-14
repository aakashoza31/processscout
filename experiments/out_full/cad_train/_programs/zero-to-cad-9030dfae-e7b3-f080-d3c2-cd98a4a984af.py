import sand3d as s3d

R_INLET = 40.0
R_OUTLET = 35.0
LENGTH = 100.0
THICKNESS = 5.0
CLEARING = 0.5
SOCKET_WIDTH = 20.0
SOCKET_HEIGHT = 30.0
SOCKET_DEPTH = 10.0
FLANGE_WIDTH = 5.0
FLANGE_THICKNESS = 3.0

inner_radius = R_INLET - THICKNESS - CLEARING
rib_height = LENGTH - 2 * THICKNESS
over = THICKNESS + CLEARING
rib_length = inner_radius * 2 + 2 * over
flange_width_total = SOCKET_WIDTH + 2 * FLANGE_WIDTH
flange_height_total = SOCKET_HEIGHT + 2 * FLANGE_WIDTH
cutter_extra = THICKNESS * 2
support_radius = 1.5
support_offset = inner_radius + THICKNESS - support_radius

housing = s3d.cylinder("Housing", 2 * R_INLET, LENGTH)
cavity = s3d.at(s3d.cone("Interior cavity", 0, LENGTH + cutter_extra, d2=2 * inner_radius), z=-THICKNESS)
s3d.cut(housing, cavity)
socket_cutter = s3d.at(s3d.box("Socket cutter", SOCKET_WIDTH, SOCKET_HEIGHT, SOCKET_DEPTH + cutter_extra), z=0)
s3d.cut(housing, socket_cutter)
flange = s3d.box("Flange", flange_width_total, flange_height_total, FLANGE_THICKNESS)
s3d.join(housing, flange)
rib = s3d.at(s3d.box("Internal rib", rib_length, 2, rib_height), z=THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(6, 0, angle=180))
s3d.join(housing, ribs)
support = s3d.at(s3d.cylinder("Support", 2 * support_radius, rib_height), x=support_offset, z=THICKNESS)
s3d.join(housing, support)
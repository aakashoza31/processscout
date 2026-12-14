import sand3d as s3d
import math

SOCKET_HEIGHT = 30.0
OUTER_RADIUS = 20.0
INNER_RADIUS_BOTTOM = 12.0
INNER_RADIUS_TOP = 8.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 6.0
TAB_THICKNESS = 3.0
TAB_HEIGHT = 4.0
SCREW_HOLE_DIA = 2.0
SCREW_SPACING = 15.0

body = s3d.cylinder("XMountSocket", 2 * OUTER_RADIUS, SOCKET_HEIGHT)
bore = s3d.cone("tapered bore", 2 * INNER_RADIUS_BOTTOM, SOCKET_HEIGHT, d2=2 * INNER_RADIUS_TOP)
s3d.cut(body, bore)
s3d.soften(body, FILLET_RADIUS, angle=20)

tab_center_offset = OUTER_RADIUS - TAB_THICKNESS / 2
tab_z = SOCKET_HEIGHT / 2
tabs = [
    s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=-tab_center_offset, z=tab_z),
    s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=tab_center_offset, z=tab_z),
]
s3d.join(body, tabs)
s3d.hole(body, SCREW_HOLE_DIA, on=s3d.grid(2, 1, SCREW_SPACING))

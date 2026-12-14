import sand3d as s3d

CIRCLE_RADIUS = 30
ELLIPSE_RX = 40
ELLIPSE_RY = 25
COVER_HEIGHT = 20
SHELL_THICKNESS = 2
RIB_HEIGHT = 12
RIB_THICKNESS = 2
RIB_SPACING = 15
RIB_MARGIN = 4
RIB_CHAMFER = 0.5
TOP_HOLE_DIAMETER = 10

outer = s3d.loft("outer shell",
    s3d.at(s3d.ellipse(2 * CIRCLE_RADIUS, 2 * CIRCLE_RADIUS)),
    s3d.at(s3d.ellipse(2 * ELLIPSE_RX, 2 * ELLIPSE_RY), z=COVER_HEIGHT))
inner = s3d.loft("inner cavity",
    s3d.at(s3d.ellipse(2 * (CIRCLE_RADIUS - SHELL_THICKNESS), 2 * (CIRCLE_RADIUS - SHELL_THICKNESS)), z=SHELL_THICKNESS),
    s3d.at(s3d.ellipse(2 * (ELLIPSE_RX - SHELL_THICKNESS), 2 * (ELLIPSE_RY - SHELL_THICKNESS)), z=COVER_HEIGHT - SHELL_THICKNESS))
s3d.cut(outer, inner)
s3d.hole(outer, TOP_HOLE_DIAMETER, depth=2 * SHELL_THICKNESS, on=outer.face("end"))
rib = s3d.box("rib", 2 * (ELLIPSE_RX - RIB_MARGIN), RIB_THICKNESS, RIB_HEIGHT)
s3d.chamfer(rib, RIB_CHAMFER)
rib = s3d.at(rib, z=SHELL_THICKNESS)
s3d.join(outer,
    s3d.at(rib, y=-ELLIPSE_RY + RIB_MARGIN),
    s3d.at(s3d.copy(rib), y=-ELLIPSE_RY + RIB_MARGIN + RIB_SPACING),
    s3d.at(s3d.copy(rib), y=-ELLIPSE_RY + RIB_MARGIN + 2 * RIB_SPACING))
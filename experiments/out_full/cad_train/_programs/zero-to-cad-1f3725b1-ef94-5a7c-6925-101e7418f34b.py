import sand3d as s3d

HUB_RADIUS = 20.0
HUB_THICKNESS = 8.0
SHAFT_DIA = 8.0
BLADE_SPAN = 60.0
BLADE_HEIGHT_ROOT = 30.0
BLADE_HEIGHT_TIP = 20.0
THICKNESS_ROOT = 12.0
THICKNESS_TIP = 6.0
LEADING_EDGE_FILLET = 4.0
TRAILING_EDGE_FILLET = 2.0
HUB_CHAMFER = 1.0
COOLING_HOLE_DIA = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 2.0

blade = s3d.loft("blade",
    s3d.at(s3d.rect(THICKNESS_ROOT, BLADE_HEIGHT_ROOT), z=0),
    s3d.at(s3d.rect(THICKNESS_TIP, BLADE_HEIGHT_TIP), z=BLADE_SPAN))
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, SHAFT_DIA)
chamfer_cut = s3d.cone("bore mouth chamfer", SHAFT_DIA + 2 * HUB_CHAMFER, HUB_CHAMFER, d2=SHAFT_DIA)
s3d.cut(hub, chamfer_cut)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=-BLADE_HEIGHT_ROOT / 2, z=BLADE_SPAN / 2)
s3d.join(hub, blade, rib)
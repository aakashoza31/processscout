import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 15.0
CAP_THICKNESS = 20.0
FLANGE_DIAMETER = 100.0
FLANGE_THICKNESS = 8.0
HOLE_DIAMETER = 40.0
MOUNT_TAB_WIDTH = 30.0
MOUNT_TAB_HEIGHT = 10.0
MOUNT_TAB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 3.0
HOLE_SPACING = 20.0
ROW_SPACING = 30.0

inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
box_center_x = MOUNT_TAB_WIDTH / 4 - MOUNT_TAB_THICKNESS / 4
body = s3d.cylinder("cap", OUTER_DIAMETER, CAP_THICKNESS)
s3d.join(body, s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS))
s3d.cut(body, s3d.cylinder("bore_tool", inner_diameter, CAP_THICKNESS))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=inner_diameter/2 + RIB_THICKNESS/2)
s3d.join(body, rib)
tab = s3d.at(s3d.box("tab", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, MOUNT_TAB_THICKNESS), x=FLANGE_DIAMETER/2 - MOUNT_TAB_THICKNESS/2)
s3d.join(body, tab)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, ROW_SPACING))
s3d.transform(body, x=-box_center_x)
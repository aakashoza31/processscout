import sand3d as s3d

ARM_LENGTH = 80
TUBE_WIDTH = 20
WALL_THICKNESS = 3
EXTRUDE_HEIGHT = 15
SLIT_WIDTH = 4
TAB_WIDTH = 12
TAB_LENGTH = 10
TAB_HEIGHT = 8
FILLET_RADIUS = 1

horizontal = s3d.box("horizontal", ARM_LENGTH, TUBE_WIDTH, EXTRUDE_HEIGHT)
vertical = s3d.box("vertical", TUBE_WIDTH, ARM_LENGTH, EXTRUDE_HEIGHT)
base_cross = s3d.join(horizontal, vertical)
inner_horizontal = s3d.box("inner_horizontal", ARM_LENGTH - 2 * WALL_THICKNESS, TUBE_WIDTH - 2 * WALL_THICKNESS, EXTRUDE_HEIGHT + 2)
inner_vertical = s3d.box("inner_vertical", TUBE_WIDTH - 2 * WALL_THICKNESS, ARM_LENGTH - 2 * WALL_THICKNESS, EXTRUDE_HEIGHT + 2)
inner_cross = s3d.join(inner_horizontal, inner_vertical)
tube = s3d.cut(base_cross, inner_cross)
slit = s3d.box("slit", ARM_LENGTH + 2, SLIT_WIDTH, EXTRUDE_HEIGHT + 2)
tube = s3d.cut(tube, slit)
s3d.fillet(tube, FILLET_RADIUS, edges="top")
tab = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT)
tab_x_pos = s3d.at(s3d.copy(tab), x=ARM_LENGTH / 2 + TAB_LENGTH / 2, z=(EXTRUDE_HEIGHT - TAB_HEIGHT) / 2)
tab_x_neg = s3d.at(s3d.copy(tab), x=-(ARM_LENGTH / 2 + TAB_LENGTH / 2), z=(EXTRUDE_HEIGHT - TAB_HEIGHT) / 2)
tab_y_pos = s3d.at(s3d.copy(tab), y=ARM_LENGTH / 2 + TAB_LENGTH / 2, rz=90, z=(EXTRUDE_HEIGHT - TAB_HEIGHT) / 2)
tab_y_neg = s3d.at(tab, y=-(ARM_LENGTH / 2 + TAB_LENGTH / 2), rz=90, z=(EXTRUDE_HEIGHT - TAB_HEIGHT) / 2)
result = s3d.join(tube, tab_x_pos, tab_x_neg, tab_y_pos, tab_y_neg)
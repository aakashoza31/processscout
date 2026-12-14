import sand3d as s3d

PLATE_WIDTH = 101.6
PLATE_HEIGHT = 203.2
TAB_WIDTH = 25.4
TAB_SPACING = 50.8
SIDE_TAB_WIDTH = 19.05
SIDE_TAB_HEIGHT = 50.8
THICKNESS = 19.05
SIDE_OFFSET = (PLATE_WIDTH + SIDE_TAB_WIDTH) / 2
SIDE_PITCH = PLATE_HEIGHT / 2
END_OFFSET = (PLATE_HEIGHT + 19.05) / 2

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, THICKNESS)
left_tab = s3d.box("Left side tab", SIDE_TAB_WIDTH, SIDE_TAB_HEIGHT, THICKNESS)
left_tabs = s3d.at(left_tab, on=s3d.grid(1, 2, 0, SIDE_PITCH), x=-SIDE_OFFSET)
right_tab = s3d.box("Right side tab", SIDE_TAB_WIDTH, SIDE_TAB_HEIGHT, THICKNESS)
right_tabs = s3d.at(right_tab, on=s3d.grid(1, 2, 0, SIDE_PITCH), x=SIDE_OFFSET)
end_tab = s3d.box("End tab", TAB_WIDTH, THICKNESS, THICKNESS)
lower_tabs = s3d.at(end_tab, on=s3d.grid(2, 1, TAB_SPACING), y=-END_OFFSET)
upper_tab = s3d.box("Upper end tab", TAB_WIDTH, THICKNESS, THICKNESS)
upper_tabs = s3d.at(upper_tab, on=s3d.grid(2, 1, TAB_SPACING), y=END_OFFSET)
s3d.join(plate, left_tabs, right_tabs, lower_tabs, upper_tabs)
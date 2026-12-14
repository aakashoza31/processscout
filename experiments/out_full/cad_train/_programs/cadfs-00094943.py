import sand3d as s3d

BAR_LENGTH = 635.0
BAR_HEIGHT = 76.2
BAR_DEPTH = 76.2
PANEL_LENGTH = 612.775
PANEL_HEIGHT = 254.0
PANEL_THICKNESS = 6.35
CUTTER_LENGTH = BAR_DEPTH - PANEL_THICKNESS

bar = s3d.box("Upper bar", BAR_LENGTH, BAR_DEPTH, BAR_HEIGHT)
bar = s3d.at(bar, z=PANEL_HEIGHT)
panel = s3d.box("Vertical plate", PANEL_LENGTH, PANEL_THICKNESS, PANEL_HEIGHT)
panel = s3d.at(panel, x=-4.7625, y=34.925)
s3d.join(bar, panel)
tool = s3d.cylinder("End rounding tool", BAR_HEIGHT, CUTTER_LENGTH)
tool = s3d.at(tool, x=-317.5, y=31.75, z=PANEL_HEIGHT + BAR_HEIGHT / 2, rx=90)
s3d.cut(bar, tool)
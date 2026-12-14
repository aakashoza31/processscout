import sand3d as s3d

FLANGE_WIDTH = 135
FLANGE_DEPTH = 10
HEIGHT = 90
PANEL_LEFT = 30
PANEL_RIGHT = 105
PANEL_DEPTH = 10
SLOT_LEFT = 40
SLOT_RIGHT = 95
SLOT_DEPTH = 25
LUG_LENGTH = 75
LUG_START_X = 30
LUG_RECT_DEPTH = 35
LUG_RADIUS = 20
LUG_CENTER_DEPTH = 45
LUG_CENTER_HEIGHT = 20
HOLE_DIAMETER = 22

flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_DEPTH, HEIGHT), y=-5)
panel = s3d.at(s3d.box("panel", PANEL_RIGHT - PANEL_LEFT, PANEL_DEPTH, HEIGHT), x=0, y=PANEL_DEPTH / 2)
s3d.join(flange, panel)
slot = s3d.at(s3d.box("relief", SLOT_RIGHT - SLOT_LEFT, SLOT_DEPTH, HEIGHT + 2), x=(SLOT_LEFT + SLOT_RIGHT) / 2 - FLANGE_WIDTH / 2)
s3d.cut(flange, slot)
profile = s3d.poly([(10, 0), (LUG_CENTER_DEPTH, 0), s3d.arc(center=(LUG_CENTER_DEPTH, LUG_CENTER_HEIGHT), r=LUG_RADIUS, start=-90, end=90), (10, 40)])
lug = s3d.extrude("lug", profile, LUG_LENGTH, on=s3d.Frame((LUG_START_X - FLANGE_WIDTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(flange, lug)
bore = s3d.at(s3d.cylinder("bore", HOLE_DIAMETER, LUG_LENGTH + 2), x=0, y=LUG_CENTER_DEPTH, z=LUG_CENTER_HEIGHT, ry=90)
s3d.cut(flange, bore)
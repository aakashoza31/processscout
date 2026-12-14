import sand3d as s3d

LENGTH = 101.6
SHELF_DEPTH = 50.8
THICKNESS = 12.7
NOTCH_RADIUS = 25.4
HOLE_RADIUS = 12.7
PANEL_DROP = 50.8
CORNER_RADIUS = 12.7

shelf = s3d.box("Bracket", LENGTH, SHELF_DEPTH, THICKNESS)
s3d.at(shelf, z=PANEL_DROP)
s3d.hole(shelf, NOTCH_RADIUS * 2, depth=THICKNESS + 2, on=s3d.Frame((0, -SHELF_DEPTH / 2, PANEL_DROP + THICKNESS / 2)))
panel = s3d.box("Panel", LENGTH, THICKNESS, PANEL_DROP + THICKNESS)
s3d.at(panel, y=SHELF_DEPTH / 2 - THICKNESS / 2)
s3d.hole(panel, HOLE_RADIUS * 2, depth=THICKNESS + 2, on=s3d.Frame((0, SHELF_DEPTH / 2 - THICKNESS / 2, THICKNESS * 2), normal=(0, 1, 0)))
s3d.fillet(panel, CORNER_RADIUS, edges="bottom")
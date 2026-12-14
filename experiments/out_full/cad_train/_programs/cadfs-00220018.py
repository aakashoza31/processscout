import sand3d as s3d

PANEL_WIDTH = 7419.6575
PANEL_HEIGHT = 6096
PANEL_THICKNESS = 138.27
OPENING_WIDTH = 726. - 0.353
OPENING_HEIGHT = 1559.6997

# Three opening-center coordinates in the panel's centered sketch frame, in millimetres.
OPENING_CENTERS = [(-2127.81, 1248.19), (-182.96, 1248.19), (-2127.81, -1201.35)]
panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
tool = s3d.extrude("opening tool", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PANEL_THICKNESS * 2)
s3d.cut(panel, s3d.at(tool, on=[s3d.Frame((x, y, -PANEL_THICKNESS / 2)) for x, y in OPENING_CENTERS]))
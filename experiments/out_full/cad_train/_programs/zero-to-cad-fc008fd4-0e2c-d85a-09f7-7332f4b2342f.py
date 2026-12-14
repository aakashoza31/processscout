import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 50
PANEL_THICKNESS = 5

profile = s3d.poly([
    (-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 10),
    s3d.arc(center=(PANEL_WIDTH / 2 - 5, PANEL_HEIGHT / 2 - 6.25), r=6.25, start=-36.87, end=216.87-73.74),
    (PANEL_WIDTH / 2 - 10, PANEL_HEIGHT / 2 - 10),
    (-PANEL_WIDTH / 2 + 10, PANEL_HEIGHT / 2 - 10),
    s3d.arc(center=(-PANEL_WIDTH / 2 + 5, PANEL_HEIGHT / 2 - 6.25), r=6.25, start=36.87, end=216.87),
    (-PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 10),
])
panel = s3d.extrude("Panel", profile, PANEL_THICKNESS)
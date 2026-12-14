import sand3d as s3d
import math

PANEL_WIDTH = 100
PANEL_HEIGHT = 60
PANEL_THICKNESS = 5
HOLE_DIAMETER = 13
HOLE_SPACING = 18
CAVITY_WIDTH = 60
CAVITY_HEIGHT = 30
CAVITY_DEPTH = 3
RIB_WIDTH = 5
RIB_HEIGHT = 2

panel = s3d.extrude("Panel", s3d.poly([
    (-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2),
    (PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 10),
    s3d.arc(center=(PANEL_WIDTH / 2, PANEL_HEIGHT / 2 - 5), r=math.sqrt(2) * 5, start=-45, end=45),
    (PANEL_WIDTH / 2, PANEL_HEIGHT / 2),
    (-PANEL_WIDTH / 2, PANEL_HEIGHT / 2),
]), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING))
s3d.pocket(panel, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=panel.face("top"))
rib = s3d.at(s3d.box("Rib", PANEL_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, rib)
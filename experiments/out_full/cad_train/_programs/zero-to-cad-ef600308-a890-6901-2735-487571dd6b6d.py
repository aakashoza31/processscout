import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 100.0
PANEL_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 11.0
HOLE_COUNT = 5
HOLE_SPACING = 15.0
EDGE_CHAMFER = 0.5
RIB_COUNT = 4

panel = s3d.extrude("panel", s3d.poly([(-39.5, -50), (39.5, -50), (40, -49.5), (40, 49.5), (39.5, 50), (-39.5, 50), (-40, 49.5), (-40, -49.5)]), PANEL_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH + 4, RIB_HEIGHT + 2), RIB_HEIGHT), y=1)
ribs = s3d.at(rib, on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(y=-10), z=PANEL_THICKNESS)
s3d.join(panel, ribs)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING))
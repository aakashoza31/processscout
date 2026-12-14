import sand3d as s3d

RAIL_LENGTH = 80.0
BOTTOM_FLANGE_WIDTH = 30.0
TOP_FLANGE_WIDTH = 20.0
WEB_HEIGHT = 15.0
SHEET_THICKNESS = 5.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0

# Explicit outline vertices after clipping each corner by the 2 mm chamfer.
CHAMFERED_PROFILE_POINTS = [
    (0.63, 1.90), (2.0, 0.0),
    (28.0, 0.0), (30.0, 2.0),
    (30.0, 13.0), (28.0, 15.0),
    (7.0, 15.0), (4.37, 13.10),
]
rail = s3d.extrude("GuideRail", s3d.poly(CHAMFERED_PROFILE_POINTS), RAIL_LENGTH)
rail = s3d.at(rail, x=-14.75, y=-6.25)
s3d.hole(rail, HOLE_DIAMETER, on=[s3d.Frame((10.75, 8.75, 60), normal=(0, 1, 0), up=(0, 0, 1))])
rib = s3d.box("StiffeningRib", RIB_WIDTH, SHEET_THICKNESS / 2, RIB_HEIGHT)
rib = s3d.at(rib, x=2.5 - 14.75, y=-1.25 - 6.25, z=36)
s3d.join(rail, rib)
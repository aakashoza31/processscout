import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
EDGE_MARGIN = 5.0
HOLE_DIAMETER = 5.0
CENTRAL_REGION_WIDTH = 40.0
CENTRAL_REGION_HEIGHT = 30.0
CENTRAL_THICK = 10.0
RELIEF_RADIUS = 12.0
RELIEF_DEPTH = 4.0
RIB_THICKNESS = 4.0
CHAMFER_SIZE = 0.5

rib_y = -(PLATE_HEIGHT / 2 - EDGE_MARGIN - RIB_THICKNESS / 2)
recenter_y = (PLATE_HEIGHT + 2 * (PLATE_WIDTH - 2 * EDGE_MARGIN) / 2 - 2 * (abs(rib_y) + (PLATE_WIDTH - 2 * EDGE_MARGIN) / 2)) / 2
# The rotated rib runs from rib_y - half-length to rib_y + half-length.
recenter_y = 14.0
base = s3d.at(s3d.box("BasePlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), y=recenter_y)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * EDGE_MARGIN, PLATE_HEIGHT - 2 * EDGE_MARGIN))
center = s3d.at(s3d.box("CentralRegion", CENTRAL_REGION_WIDTH, CENTRAL_REGION_HEIGHT, CENTRAL_THICK), y=recenter_y)
s3d.join(base, center)
s3d.pocket(base, s3d.circle(2 * RELIEF_RADIUS), depth=RELIEF_DEPTH, on=base.face("bottom"))
rib = s3d.at(s3d.box("VerticalRib", PLATE_WIDTH - 2 * EDGE_MARGIN, RIB_THICKNESS, PLATE_THICKNESS / 2), y=rib_y + recenter_y, rz=90)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
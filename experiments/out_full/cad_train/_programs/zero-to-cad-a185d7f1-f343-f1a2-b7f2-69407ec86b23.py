import sand3d as s3d
import math
OUTER_DIA = 30.0
INNER_DIA = 20.0
RAIL_LENGTH = 80.0
CHANNEL_WIDTH = 12.0
CHANNEL_DEPTH = 4.0
CHAMFER_DEPTH = 1.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
RIB_LENGTH = 15.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
rail = s3d.tube("Rail", OUTER_DIA, INNER_DIA, RAIL_LENGTH)
channel = s3d.at(s3d.box("Channel", CHANNEL_DEPTH, CHANNEL_WIDTH, RAIL_LENGTH), x=OUTER_DIA / 2 - CHANNEL_DEPTH / 2)
s3d.cut(rail, channel)
s3d.hole(rail, HOLE_DIA, depth=OUTER_DIA + RAIL_LENGTH, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_LENGTH), x=INNER_DIA / 2 + RIB_THICKNESS / 2)
s3d.join(rail, rib)
wedge = s3d.at(s3d.box("Wedge", OUTER_DIA, CHAMFER_DEPTH, CHAMFER_DEPTH), z=RAIL_LENGTH - CHAMFER_DEPTH)
wedge = s3d.at(wedge, ry=45)
s3d.cut(rail, wedge)
s3d.chamfer(rail, 0.2, angle=30)
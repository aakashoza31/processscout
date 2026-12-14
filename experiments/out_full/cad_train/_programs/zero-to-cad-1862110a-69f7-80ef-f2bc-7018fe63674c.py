import sand3d as s3d
import math

TRI_SIDE = 40.0
TRI_RADIUS = TRI_SIDE / math.sqrt(3)
HEIGHT = 30.0
TOP_RADIUS = TRI_RADIUS + HEIGHT
HOLE_DIAMETER = 8.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 15.0

bottom = s3d.at(s3d.polygon(3, TRI_RADIUS), rz=90, z=CHAMFER_DISTANCE)
top = s3d.at(s3d.circle(2 * TOP_RADIUS), z=HEIGHT)
part = s3d.loft("lofted part", bottom, top)
s3d.hole(part, HOLE_DIAMETER)
s3d.hole(part, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=part.face("end"))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=RIB_HEIGHT / 2)
rib2 = s3d.at(s3d.copy(rib), rz=90)
s3d.join(part, rib, rib2)
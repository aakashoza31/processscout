import sand3d as s3d
import math

HANDLE_LENGTH = 80.0
HANDLE_RADIUS = 15.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 3.0
RIB_MARGIN = 5.0
POCKET_RADIUS = 6.0
POCKET_DEPTH = 20.0
CHAMFER_DISTANCE = 2.0

ARC_MID_RADIUS = HANDLE_RADIUS + 3
ARC_CENTER_RADIUS = HANDLE_RADIUS - ((ARC_MID_RADIUS - HANDLE_RADIUS) ** 2 + (HANDLE_LENGTH / 2) ** 2) / (2 * (ARC_MID_RADIUS - HANDLE_RADIUS))
ARC_RADIUS = ARC_MID_RADIUS - ARC_CENTER_RADIUS
profile = s3d.poly([(0, 0), s3d.arc(center=(ARC_CENTER_RADIUS, HANDLE_LENGTH / 2), r=ARC_RADIUS, start=-8.48, end=8.48), (0, HANDLE_LENGTH)])
handle = s3d.revolve("Handle", profile)
handle = s3d.at(handle, x=-1.5)
rib_height = HANDLE_LENGTH - 2 * RIB_MARGIN
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, rib_height), x=15, z=RIB_MARGIN)
s3d.join(handle, rib)
s3d.hole(handle, POCKET_RADIUS * 2, depth=POCKET_DEPTH, on=s3d.Frame((0, 0, HANDLE_LENGTH)).move(x=-1.5))
s3d.chamfer(handle, CHAMFER_DISTANCE, edges="top", angle=30)
import sand3d as s3d
import math

HUB_DIAMETER = 60.0
HUB_THICKNESS = 12.0
SHOULDER_ANGLE_DEG = 20.0
SHOULDER_LENGTH = 20.0
BORE_DIAMETER = 30.0
CHAMFER_SIZE = 1.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 8.0

inner_radius = BORE_DIAMETER / 2
outer_radius = HUB_DIAMETER / 2
shoulder_extension = SHOULDER_LENGTH * math.tan(math.radians(SHOULDER_ANGLE_DEG))
top_z = HUB_THICKNESS + SHOULDER_LENGTH
shoulder_edge = math.hypot(shoulder_extension, SHOULDER_LENGTH)
hub = s3d.revolve("Hub", [
    (inner_radius + CHAMFER_SIZE, 0),
    (outer_radius - CHAMFER_SIZE, 0),
    (outer_radius, CHAMFER_SIZE),
    (outer_radius, HUB_THICKNESS - CHAMFER_SIZE),
    (outer_radius + CHAMFER_SIZE * HUB_THICKNESS / shoulder_edge, HUB_THICKNESS + CHAMFER_SIZE * shoulder_extension / shoulder_edge),
    (outer_radius + shoulder_extension - CHAMFER_SIZE * HUB_THICKNESS / shoulder_edge, top_z - CHAMFER_SIZE * shoulder_extension / shoulder_edge),
    (outer_radius + shoulder_extension - CHAMFER_SIZE, top_z),
    (inner_radius + CHAMFER_SIZE, top_z),
    (inner_radius, top_z - CHAMFER_SIZE),
    (inner_radius, CHAMFER_SIZE),
])
s3d.hole(hub, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.ring(2, HUB_DIAMETER / 2 - 5).move(z=top_z))
outer_groove = s3d.cylinder("OuterGroove", HUB_DIAMETER - 1.6, 1.5 + CHAMFER_SIZE * 2)
s3d.cut(hub, s3d.at(outer_groove, z=HUB_THICKNESS + SHOULDER_LENGTH / 2 - (1.5 + CHAMFER_SIZE * 2) / 2))
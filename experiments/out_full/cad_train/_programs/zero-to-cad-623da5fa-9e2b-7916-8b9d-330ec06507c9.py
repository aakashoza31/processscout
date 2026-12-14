import sand3d as s3d
import math
HUB_RADIUS = 30.0
HUB_LENGTH = 50.0
SHOULDER_RADIUS = 20.0
SHOULDER_LENGTH = 20.0
FILLET_RADIUS = 3.0
THROUGH_HOLE_DIAMETER = 10.0
SPLINE_TOOTH_WIDTH = 4.0
SPLINE_TOOTH_HEIGHT = 6.0
SPLINE_PITCH = 12.0
SPLINE_KEY_DEPTH = 4.0
SEAL_CAP_THICKNESS = 5.0
SEAL_CAP_RADIUS = HUB_RADIUS - 5.0
SEAL_GROOVE_DEPTH = 2.0
SEAL_GROOVE_WIDTH = 3.0
CHAMFER_DISTANCE = 0.5
TEETH_COUNT = int(360.0 / SPLINE_PITCH)

hub = s3d.cylinder("Parametric hub", HUB_RADIUS * 2, HUB_LENGTH)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_RADIUS * 2, SHOULDER_LENGTH), z=HUB_LENGTH)
hub = s3d.join(hub, shoulder)
s3d.fillet(hub, FILLET_RADIUS)
s3d.hole(hub, THROUGH_HOLE_DIAMETER)
s3d.chamfer(hub, CHAMFER_DISTANCE, edges="all", angle=30.0)
cutters = s3d.at(s3d.extrude("spline key cutter", s3d.rect(SPLINE_TOOTH_WIDTH, SPLINE_TOOTH_HEIGHT), SPLINE_KEY_DEPTH), on=s3d.ring(TEETH_COUNT, HUB_RADIUS - SPLINE_KEY_DEPTH / 2), z=HUB_LENGTH / 2)
s3d.cut(hub, cutters)
cap_z = HUB_LENGTH + SHOULDER_LENGTH
cap = s3d.cylinder("seal cap", SEAL_CAP_RADIUS * 2, SEAL_CAP_THICKNESS)
cap = s3d.at(cap, z=cap_z)
s3d.pocket(cap, s3d.circle((SEAL_CAP_RADIUS - SEAL_GROOVE_WIDTH) * 2), depth=SEAL_GROOVE_DEPTH, on=cap.face("bottom"))
hub = s3d.join(hub, cap)
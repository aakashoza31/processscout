import sand3d as s3d
import math
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 6.0
HINGE_RADIUS = 5.0
LATCH_WIDTH = 8.0
LATCH_RADIUS = 4.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 25.0
MOUNT_HOLE_OFFSET = 12.0
FILLET_RADIUS = 1.5
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 10.0
COUNTERSINK_DIA = MOUNT_HOLE_DIA * 1.5
COUNTERSINK_ANGLE = 45.0
COUNTERSINK_DEPTH = (COUNTERSINK_DIA - MOUNT_HOLE_DIA) / (2 * math.tan(math.radians(COUNTERSINK_ANGLE)))
profile = s3d.poly([(-49.5, -15), (30.5, -15), (30.5, -4), s3d.arc(center=(30.5, 0), r=LATCH_RADIUS, start=-90, end=90), (30.5, 15), (-49.5, 15)])
base = s3d.extrude('bracket_base', profile, BRACKET_THICKNESS)
pin = s3d.at(s3d.cylinder('hinge_pin', 2*HINGE_RADIUS, BRACKET_THICKNESS), x=-49.5, y=0)
s3d.fillet(pin, FILLET_RADIUS, edges='top bottom')
s3d.join(base, pin)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING).move(x=-12.5), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
s3d.pocket(base, s3d.rect(RIB_THICKNESS, RIB_HEIGHT), depth=RIB_HEIGHT, on=base.face('bottom').move(x=18.5))
s3d.pocket(base, s3d.rect(RIB_THICKNESS, RIB_HEIGHT), depth=RIB_HEIGHT, on=base.face('bottom').move(x=4.5))
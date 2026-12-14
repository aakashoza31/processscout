import sand3d as s3d
OUTER_RADIUS = 8.0
INNER_RADIUS = 7.25
PIN_RADIUS = 0.4
PIN_OFFSET = 7.25
BODY_HEIGHT = 15.0
PIN_HEIGHT = 5.0
CUT_SPAN = 25.0
ARC_MID_Y = 1.63
ARC_MID_Z = 7.39
body = s3d.tube("Annular body", OUTER_RADIUS * 2, INNER_RADIUS * 2, BODY_HEIGHT)
cut_path = s3d.spline([(-8.0, 5.0), (ARC_MID_Y, ARC_MID_Z), (8.0, 15.0)], tangents=((1, 0), (1, 1)))
profile = s3d.poly([(-8.0, 17.0), (-8.0, 5.0), cut_path, (8.0, 17.0)])
cutter = s3d.extrude("Ramp cutter", profile, CUT_SPAN, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, cutter)
pins = s3d.at(s3d.cylinder("Pin", PIN_RADIUS * 2, PIN_HEIGHT), on=s3d.ring(4, PIN_OFFSET))
s3d.join(body, pins)
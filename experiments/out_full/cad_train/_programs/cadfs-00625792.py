import sand3d as s3d

BASE_RADIUS = 39.7
BASE_THICKNESS = 5.9
SHOULDER_RADIUS = 36.25
SHOULDER_THICKNESS = 3.1
PIN_RADIUS = 5.6
PIN_HEIGHT = 8.9
UNDERSIDE_RECESS_RADIUS = 36.85
UNDERSIDE_RECESS_DEPTH = 4.1
INNER_RECESS_RADIUS = 24.25
INNER_RECESS_DEPTH = 3.2
PIN_HOLE_RADIUS = 3.55
PIN_HOLE_DEPTH = 7.5
TOP_CHAMFER_WIDTH = 0.8

part = s3d.cylinder("Part", 2 * BASE_RADIUS, BASE_THICKNESS)
shoulder = s3d.at(s3d.cylinder("Shoulder", 2 * SHOULDER_RADIUS, SHOULDER_THICKNESS), z=BASE_THICKNESS)
pin_bottom = BASE_THICKNESS + SHOULDER_THICKNESS
pin = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), z=pin_bottom)
s3d.join(part, shoulder, pin)
s3d.cut(part,
    s3d.cylinder("Outer recess tool", 2 * UNDERSIDE_RECESS_RADIUS, UNDERSIDE_RECESS_DEPTH),
    s3d.at(s3d.cylinder("Inner recess tool", 2 * INNER_RECESS_RADIUS, INNER_RECESS_DEPTH), z=UNDERSIDE_RECESS_DEPTH),
    s3d.at(s3d.cylinder("Pin hole tool", 2 * PIN_HOLE_RADIUS, PIN_HOLE_DEPTH), z=pin_bottom + PIN_HEIGHT - PIN_HOLE_DEPTH))
s3d.chamfer(part, TOP_CHAMFER_WIDTH, edges="top", angle=30)
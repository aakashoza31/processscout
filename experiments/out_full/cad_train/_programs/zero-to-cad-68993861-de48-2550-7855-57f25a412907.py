import sand3d as s3d

COLLAR_HEIGHT = 20.0
BORE_DIAMETER = 12.0
INNER_RADIUS = 20.0
FLANGE_RADIUS = 35.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
TAP_HOLE_DIAMETER = 5.5
HOLE_OFFSET_RADIUS = (INNER_RADIUS + FLANGE_RADIUS) / 2.0
SLOT_WIDTH = 6.0

part = s3d.cylinder("Flanged collar", 2 * FLANGE_RADIUS, COLLAR_HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
s3d.hole(part, BORE_DIAMETER)
slot_length = FLANGE_RADIUS - INNER_RADIUS
slot = s3d.at(s3d.box("Radial slot", SLOT_WIDTH, slot_length, COLLAR_HEIGHT), x=HOLE_OFFSET_RADIUS)
s3d.cut(part, slot)
s3d.hole(part, TAP_HOLE_DIAMETER, on=s3d.ring(2, HOLE_OFFSET_RADIUS, start=0, angle=180))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="cut")
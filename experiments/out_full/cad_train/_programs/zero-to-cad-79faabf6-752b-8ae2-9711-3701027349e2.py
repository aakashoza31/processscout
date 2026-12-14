import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 4.0
PAD_RADIUS = INNER_DIAMETER / 2 + 2.0
PAD_HEIGHT = 5.0
OVERLAP = 0.5
RIM_BEVEL = 2.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0

HOLE_RADIUS = (INNER_DIAMETER / 2 + OUTER_DIAMETER / 2) / 2
PAD_BOTTOM = PLATE_THICKNESS - OVERLAP
PAD_TOP = PAD_BOTTOM + PAD_HEIGHT + OVERLAP
PAD_BEVEL_START = PAD_TOP - RIM_BEVEL

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
rib_center = INNER_DIAMETER / 2 + RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, PLATE_THICKNESS), x=rib_center)
ribs = s3d.at(rib, on=s3d.ring(4, rib_center))
s3d.join(plate, ribs)

pad_side = s3d.at(s3d.cylinder("Pad", PAD_RADIUS * 2, PAD_BEVEL_START - PAD_BOTTOM), z=PAD_BOTTOM)
pad_rim = s3d.at(s3d.cone("Pad bevel", PAD_RADIUS * 2, RIM_BEVEL, d2=(PAD_RADIUS - RIM_BEVEL) * 2), z=PAD_BEVEL_START)
s3d.join(plate, pad_side, pad_rim)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_RADIUS))
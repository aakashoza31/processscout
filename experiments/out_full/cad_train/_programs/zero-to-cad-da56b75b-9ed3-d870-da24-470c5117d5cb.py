import sand3d as s3d

OUTER_DIAMETER = 80.0
COVER_HEIGHT = 20.0
THICKNESS = 5.0
LIP_WIDTH = 4.0
LIP_HEIGHT = 3.0
FILLET_RADIUS = 1.0
CABLE_HOLE_DIAMETER = 6.0
CABLE_HOLE_OFFSET = 20.0
TOOTH_WIDTH = 5.0
TOOTH_HEIGHT = 2.0
TOOTH_COUNT = 12

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - THICKNESS
cutter_clearance = TOOTH_HEIGHT / 100

cover = s3d.extrude("cover", s3d.circle(OUTER_DIAMETER), COVER_HEIGHT)
s3d.hole(cover, inner_radius * 2, depth=COVER_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", 2 * (outer_radius + LIP_WIDTH), LIP_HEIGHT), z=COVER_HEIGHT)
s3d.join(cover, lip)
s3d.soften(cover, FILLET_RADIUS, angle=30)
notch = s3d.at(s3d.box("tooth cutter", TOOTH_WIDTH, TOOTH_HEIGHT, TOOTH_HEIGHT + cutter_clearance), z=-TOOTH_HEIGHT/2 + cutter_clearance/2)
s3d.cut(cover, s3d.at(notch, on=s3d.ring(TOOTH_COUNT, outer_radius + LIP_WIDTH/2)))
s3d.hole(cover, CABLE_HOLE_DIAMETER, on=(CABLE_HOLE_OFFSET, 0))
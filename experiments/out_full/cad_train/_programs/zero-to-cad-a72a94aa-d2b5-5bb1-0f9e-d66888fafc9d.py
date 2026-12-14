import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_CHAMFER = 1.0
SHOULDER_DIAMETER = 40.0
SHOULDER_HEIGHT = 12.0
HOLE_DIAMETER = 10.0
CENTRAL_DIAMETER = 12.0
RIB_WIDTH = 6.0
RIB_DEPTH = 30.0
RIB_HEIGHT = 10.0
plate_profile = s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)])
plate = s3d.at(s3d.extrude("plate", plate_profile, PLATE_THICKNESS), z=SHOULDER_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER, on=[(-20, -15), (20, -15), (-20, 15), (20, 15)])
s3d.hole(plate, CENTRAL_DIAMETER, on=(0, 0), depth=PLATE_THICKNESS)
shoulder = s3d.extrude("shoulder", s3d.circle(SHOULDER_DIAMETER), SHOULDER_HEIGHT)
s3d.hole(shoulder, HOLE_DIAMETER, on=(0, 0))
bottom = shoulder.face("bottom")
s3d.pocket(shoulder, s3d.rect(RIB_WIDTH, RIB_DEPTH), depth=RIB_HEIGHT, on=[bottom.move(x=-20), bottom.move(x=20)])
s3d.join(plate, shoulder)
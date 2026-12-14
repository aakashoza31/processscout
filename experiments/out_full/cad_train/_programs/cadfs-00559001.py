import sand3d as s3d

PLATE_RADIUS = 24.0
PLATE_THICKNESS = 5.5
EAR_OFFSET = 25.5
EAR_RADIUS = 7.5
BOLT_HOLE_RADIUS = 3.5
BORE_RADIUS = 13.75
BOSS_RADIUS = 18.0
LINE_X_OUTER = 30.72
LINE_Y_OUTER = 5.39
LINE_X_INNER = 15.12
LINE_Y_INNER = 18.64

# Eight straight web vertices connect the plate circle to the opposed ear circles.
WEB_OUTLINE = [(-LINE_X_OUTER, -LINE_Y_OUTER), (-LINE_X_INNER, -LINE_Y_INNER), (LINE_X_INNER, -LINE_Y_INNER), (LINE_X_OUTER, -LINE_Y_OUTER), (LINE_X_OUTER, LINE_Y_OUTER), (LINE_X_INNER, LINE_Y_INNER), (-LINE_X_INNER, LINE_Y_INNER), (-LINE_X_OUTER, LINE_Y_OUTER)]
web = s3d.extrude("Web", s3d.poly(WEB_OUTLINE), PLATE_THICKNESS)
plate = s3d.extrude("Flange", s3d.circle(PLATE_RADIUS * 2), PLATE_THICKNESS)
ears = s3d.at(s3d.cylinder("Ear", EAR_RADIUS * 2, PLATE_THICKNESS), on=s3d.ring(2, EAR_OFFSET, start=0, angle=180))
s3d.join(plate, web, ears)
s3d.hole(plate, BOLT_HOLE_RADIUS * 2, on=s3d.ring(2, EAR_OFFSET, start=0, angle=180), csk=(EAR_RADIUS * 2, 90))
s3d.hole(plate, BORE_RADIUS * 2, depth=PLATE_THICKNESS)
# Radius-height coordinate pairs of the boss profile; sketch radii are rounded to 0.01 mm.
BOSS_PROFILE = [(BORE_RADIUS, PLATE_THICKNESS), (BOSS_RADIUS, PLATE_THICKNESS), (BOSS_RADIUS, 7.25), (16.60, 7.25), (16.60, 9.25), (BOSS_RADIUS, 9.25), (BOSS_RADIUS, 11.0), (15.50, 11.0), (15.50, 17.0), (BOSS_RADIUS, 17.0), (BOSS_RADIUS, 18.5), (BORE_RADIUS, 18.5)]
boss = s3d.revolve("SteppedBoss", BOSS_PROFILE)

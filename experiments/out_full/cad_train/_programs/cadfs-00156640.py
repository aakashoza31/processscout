import sand3d as s3d

HEIGHT = 10.795
CENTRAL_RADIUS = 14.2875
LOBE_RADIUS = 3.97
LOBE_CENTER_RADIUS = 15.08
INITIAL_BORE_RADIUS = 9.525
COUNTERBORE_RADIUS = 11.1125
COUNTERBORE_DEPTH = 8.89

body = s3d.extrude("body", s3d.circle(CENTRAL_RADIUS * 2), HEIGHT)
lobes = s3d.at(s3d.cylinder("lobe", LOBE_RADIUS * 2, HEIGHT), on=s3d.ring(3, LOBE_CENTER_RADIUS, start=90))
s3d.join(body, lobes)
s3d.hole(body, INITIAL_BORE_RADIUS * 2)
s3d.hole(body, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=body.face("top"))
import sand3d as s3d
BOTTOM_RADIUS = 10.0
BULB_MID_HEIGHT = 25.0
BULB_JOIN_HEIGHT = 50.0
NECK_HEIGHT = 80.0
FLANGE_RADIUS = 15.0
FLANGE_HEIGHT = 5.0
FILLET_RADIUS = 8.0
profile = [(0, 0), (BOTTOM_RADIUS, 0), s3d.spline([(10,0),(15,6),(18,15),(19.08,25),(18,35),(15,44),(10,50)]), (3.42,64.32), (5,80), (15,80), (15,85), (0,85)]
s3d.revolve("RevolvedPart", profile)
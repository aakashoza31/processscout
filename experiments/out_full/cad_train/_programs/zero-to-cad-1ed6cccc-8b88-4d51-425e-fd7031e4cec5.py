import sand3d as s3d

TEETH_NUMBER = 88
GEAR_HEIGHT = 20.0
BIG_RADIUS = 30.0
SMALL_RADIUS = 15.0
TOOTH_DEPTH = 5.0
FILLET_RADIUS = 0.5

gear = s3d.cone("Gear", BIG_RADIUS * 2, GEAR_HEIGHT, d2=SMALL_RADIUS * 2)
s3d.chamfer(gear, FILLET_RADIUS, edges="bottom", angle=30)
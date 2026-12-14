import sand3d as s3d

OUTER_D = 80
FLANGE_T = 4
HUB_D = 40
HUB_H = 9
BORE_D = 32
BOLT_D = 5
BOLT_PITCH = 48

flange = s3d.cylinder("flange", OUTER_D, FLANGE_T)
s3d.chamfer(flange, 1, edges="top bottom")
hub = s3d.at(s3d.cylinder("hub", HUB_D, HUB_H), z=FLANGE_T)
s3d.join(flange, hub)
s3d.hole(flange, BORE_D)
s3d.hole(flange, BOLT_D, on=s3d.ring(4, BOLT_PITCH / 2, start=45))
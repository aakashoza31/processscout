import sand3d as s3d

FLANGE_D = 200
WIDTH = 80
FLANGE_T = 5
BARREL_D = 145
BORE_D = 25

left = s3d.cylinder("left flange", FLANGE_D, FLANGE_T)
barrel = s3d.at(s3d.cylinder("barrel", BARREL_D, WIDTH - 2 * FLANGE_T), z=FLANGE_T)
right = s3d.at(s3d.cylinder("right flange", FLANGE_D, FLANGE_T), z=WIDTH - FLANGE_T)
spool = s3d.join(left, barrel, right)
s3d.hole(spool, BORE_D)
spool = s3d.at(spool, rx=90)
import sand3d as s3d

BASE_RADIUS = 150
TOP_RADIUS = 100
LOFT_HEIGHT = 20
CAVITY_BASE_RADIUS = 140
CAVITY_TOP_RADIUS = 110
CAVITY_HEIGHT = 10
STUD_RADIUS = 2.5
STUD_OFFSET = 145
STUD_DEPTH = 3

body = s3d.cone("Dish", BASE_RADIUS * 2, LOFT_HEIGHT, d2=TOP_RADIUS * 2)
cavity = s3d.cone("Cavity", CAVITY_BASE_RADIUS * 2, CAVITY_HEIGHT, d2=CAVITY_TOP_RADIUS * 2)
s3d.cut(body, cavity)
studs = s3d.at(s3d.cylinder("Studs", STUD_RADIUS * 2, STUD_DEPTH), on=s3d.ring(4, STUD_OFFSET))
s3d.join(body, studs)
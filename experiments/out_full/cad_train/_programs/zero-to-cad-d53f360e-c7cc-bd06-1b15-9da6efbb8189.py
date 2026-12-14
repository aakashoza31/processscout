import sand3d as s3d

MAIN_D = 40
MAIN_H = 80
MAIN_BORE = 33
BRANCH_D = 24
BRANCH_L = 45
BRANCH_BORE = 16

body = s3d.cylinder("outer riser", MAIN_D, MAIN_H)
branch = s3d.at(s3d.cylinder("branch boss", BRANCH_D, BRANCH_L), x=0, y=BRANCH_L / 2, z=MAIN_H / 2, rx=90)
s3d.join(body, branch)
riser_bore = s3d.at(s3d.cylinder("riser bore", MAIN_BORE, MAIN_H + 2), z=-1)
side_bore = s3d.at(s3d.cylinder("branch bore", BRANCH_BORE, BRANCH_L + 2), x=0, y=(BRANCH_L + 2) / 2, z=MAIN_H / 2, rx=90)
s3d.cut(body, riser_bore, side_bore)
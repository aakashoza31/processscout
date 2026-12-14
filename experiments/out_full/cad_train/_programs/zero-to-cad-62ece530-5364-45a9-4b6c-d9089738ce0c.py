import sand3d as s3d

WIDTH = 80
DEPTH = 60
PLATE_T = 5
TOTAL_H = 19.4
HOLE_D = 18
RIB_W = 3
FOOT_H = 1.5
TAB_W = 5
TAB_D = 5

plate = s3d.box("plate", WIDTH, DEPTH, PLATE_T)
s3d.hole(plate, HOLE_D)
foot_profile = s3d.poly([(-15, 14), (-12, 14), (3, -2), (0, -2)])
foot = s3d.extrude("foot", foot_profile, FOOT_H)
foot = s3d.at(foot, z=PLATE_T)
tab = s3d.box("tab", TAB_W, TAB_D, TOTAL_H - PLATE_T)
tab = s3d.at(tab, x=-13.5, y=11.5, z=PLATE_T)
s3d.join(plate, foot, tab)